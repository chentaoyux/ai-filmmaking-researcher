"""Unified CLI entrypoint for AI Filmmaking Researcher."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path

from researcher import config
from researcher.ops.audit import run_audit
from researcher.ops.backfill import run_backfill
from researcher.ops.recover import run_recover_media
from researcher.ops.verify import verify_seed
from researcher.ops.runtime import doctor, writer_run, retry_transient, error_kind
from researcher.ops.research_validate import validate_research
from researcher.providers.base import ProviderError
from researcher.providers.registry import list_providers, resolve_provider
from researcher.reporting.generator import generate_reports
from researcher.skills_manager import (
    install_skills,
    print_skills_summary,
    validate_registry,
)
from researcher.sources.browser import open_browser
from researcher.sources.higgsfield import SEED_URL, canonical_url, fetch_article, fetch_feed
from researcher.storage.db import (
    archive_article,
    connect_db,
    discover_articles,
    search_library,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ai-research",
        description="AI Filmmaking Researcher — 研究采集、知识库管理与技能沉淀工具链",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_search = sub.add_parser("search", help="检索知识库正文、笔记与中文研读")
    p_search.add_argument("keyword", nargs="?", default="", help="搜索关键词")

    p_fetch = sub.add_parser("fetch", help="定向抓取并归档单篇公开文章")
    p_fetch.add_argument("url", help="文章完整 URL")

    p_scan = sub.add_parser("scan", help="扫描社区公开文章列表（不抓取正文）")
    p_scan.add_argument("--pages", type=int, default=3, help="滚动观察轮数")

    p_daily = sub.add_parser("daily", help="日常巡检：扫描并增量抓取新文章与过期复核")
    p_daily.add_argument("--pages", type=int, default=3, help="滚动观察轮数")
    p_daily.add_argument("--limit", type=int, default=4, help="本次最多抓取篇数")

    p_research = sub.add_parser("research", help="验证 P1 研究卡片、参数快照和实验协议")
    p_research.add_argument("action", choices=["validate"])
    p_doctor = sub.add_parser("doctor", help="检查运行环境与浏览器")
    p_doctor.add_argument("--require-browser", action="store_true", help="浏览器不可用时返回失败")
    p_ask = sub.add_parser("ask", help="调用检索型模型回答研究问题（需供应商 API 密钥）")
    p_ask.add_argument("question", help="研究问题")
    p_ask.add_argument(
        "--provider", default="perplexity", help="供应商名称，默认 perplexity"
    )
    p_ask.add_argument("--model", default=None, help="覆盖供应商默认模型")
    p_ask.add_argument(
        "--no-system", action="store_true", help="不发送默认研究系统提示词"
    )
    p_ask.add_argument("--json", action="store_true", help="以 JSON 输出回答与来源")
    sub.add_parser("providers", help="列出已注册的回答供应商")

    sub.add_parser("report", help="刷新 library/index.md、weekly.md 与单篇 notes.md")
    sub.add_parser("seed", help="在空库导入基准列表与验收样本")
    sub.add_parser("verify", help="对照基准样本校验完整性")

    p_backfill = sub.add_parser("backfill", help="并发历史回填未归档文章")
    p_backfill.add_argument("--workers", type=int, default=4, help="并发浏览器数")
    p_backfill.add_argument("--errors-only", action="store_true", help="仅重试 error 状态文章")

    sub.add_parser("audit", help="全量完整性审计并生成 check.md 与 backfill.md")

    p_recover = sub.add_parser("recover-media", help="定向修复存在媒体缺口的归档文章")
    p_recover.add_argument("--workers", type=int, default=3, help="并发浏览器数")

    p_skills = sub.add_parser(
        "skills", help="管理主技能(.agents/skills)与产出技能(skills/)台账及安装"
    )
    skills_sub = p_skills.add_subparsers(dest="skills_action")
    skills_sub.add_parser("list", help="列出主技能与产出技能台账")
    skills_sub.add_parser("validate", help="校验磁盘目录与 skills/registry.json 一致性")

    p_install = skills_sub.add_parser(
        "install", help="将产出技能同步安装到指定 Agent 技能目录（默认 ~/.agents/skills）"
    )
    p_install.add_argument("names", nargs="*", help="要安装的技能名称")
    p_install.add_argument("--all", action="store_true", dest="install_all", help="安装全部产出技能")
    p_install.add_argument(
        "--include-core", action="store_true", help="与 --all 配合时一并安装主技能"
    )
    p_install.add_argument(
        "--target", type=Path, default=None, help="目标目录（默认 ~/.agents/skills）"
    )
    p_install.add_argument("--dry-run", action="store_true", help="仅显示安装计划，不写入")
    p_install.add_argument("--replace", action="store_true", help="显式允许替换同名技能，保留备份")
    p_install.add_argument(
        "--symlink", action="store_true", help="使用软链接而非拷贝安装"
    )

    return parser


def main(argv: list[str] | None = None) -> int:
    # The CLI emits Chinese research metadata. Windows redirected/CI streams
    # can default to cp1252 even when file contents are UTF-8.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "research":
        errors = validate_research()
        if errors:
            for err in errors:
                print("ERROR:", err)
            return 1
        print("PASS: 20 cards, model evidence snapshot, 3 planned A/B experiments")
        return 0
    if args.command == "doctor":
        return doctor(args.require_browser)
    if args.command in {"fetch", "scan", "daily", "seed", "report", "audit", "backfill", "recover-media"}:
        with writer_run(args.command) as run:
            code = _execute(args)
            run["exit_code"] = code
            return code
    return _execute(args)


def _execute(args: argparse.Namespace) -> int:
    if args.command == "providers":
        for name in list_providers():
            provider = resolve_provider(name)
            print(f"{provider.name}\t{provider.domain}\t{provider.default_model}\t{provider.api_key_env}")
        return 0

    if args.command == "ask":
        try:
            provider = resolve_provider(args.provider)
            options: dict[str, object] = {"model": args.model}
            if args.no_system:
                options["system"] = None
            result = provider.answer(args.question, **options)
        except ValueError as exc:
            print("ERROR:", exc)
            return 1
        except ProviderError as exc:
            print("ERROR:", exc)
            return 1
        if args.json:
            print(
                json.dumps(
                    {
                        "provider": result.provider,
                        "model": result.model,
                        "text": result.text,
                        "citations": list(result.citations),
                        "usage": result.usage,
                    },
                    ensure_ascii=False,
                    indent=2,
                )
            )
        else:
            print(result.text)
            for index, url in enumerate(result.citations, 1):
                print(f"[{index}] {url}")
        return 0

    if args.command == "skills":
        action = args.skills_action or "list"
        if action == "list":
            print_skills_summary()
            return 0
        if action == "validate":
            errors = validate_registry()
            if errors:
                for err in errors:
                    print("ERROR:", err)
                return 1
            print("PASS: skills/registry.json 与磁盘目录完全一致。")
            return 0
        if action == "install":
            install_skills(
                names=args.names,
                target_dir=args.target,
                install_all=args.install_all,
                include_core=args.include_core,
                symlink=args.symlink,
                dry_run=args.dry_run,
                replace=args.replace,
            )
            return 0

    if args.command == "backfill":
        return run_backfill(workers=args.workers, errors_only=args.errors_only)

    if args.command == "audit":
        run_audit()
        return 0

    if args.command == "recover-media":
        return run_recover_media(workers=args.workers)

    conn = connect_db()
    errors: list[str] = []
    try:
        if args.command == "search":
            for path, line_no, snippet in search_library(conn, args.keyword):
                print(path, line_no, snippet)
            return 0

        if args.command == "verify":
            verify_seed(conn)
            return 0

        if args.command == "seed":
            if not conn.execute("SELECT 1 FROM feed LIMIT 1").fetchone():
                discover_articles(
                    conn, config.read_json(config.SEEDS_DIR / "baseline.json")
                )
            if not conn.execute(
                "SELECT 1 FROM latest WHERE url=?", (SEED_URL,)
            ).fetchone():
                archive_article(
                    conn, config.read_json(config.SEEDS_DIR / "sample.json")
                )
            verify_seed(conn)

        elif args.command in ("scan", "daily", "fetch"):
            with open_browser() as page:
                jobs: list[str] = []
                if args.command == "fetch":
                    jobs = [canonical_url(args.url)]
                else:
                    discover_articles(conn, retry_transient(lambda: fetch_feed(page, args.pages)))
                    if args.command == "daily":
                        cutoff = (
                            datetime.now().astimezone() - timedelta(days=7)
                        ).isoformat()
                        jobs = [
                            r[0]
                            for r in conn.execute(
                                """
                                SELECT url FROM feed
                                WHERE status != 'saved' OR checked IS NULL OR julianday(checked) < julianday(?)
                                ORDER BY
                                    CASE status
                                        WHEN 'new' THEN 0
                                        WHEN 'error' THEN 1
                                        WHEN 'baseline' THEN 2
                                        ELSE 3
                                    END,
                                    checked,
                                    first_seen
                                LIMIT ?
                                """,
                                (cutoff, max(1, args.limit)),
                            )
                        ]


                for url in jobs:
                    try:
                        archive_article(conn, retry_transient(lambda: fetch_article(page, url)))
                    except Exception as exc:
                        print("FAILED", url, error_kind(exc), type(exc).__name__)
                        errors.append(url)
                        with conn:
                            conn.execute(
                                """
                                INSERT INTO feed VALUES(?,?,?,NULL,'error',?,?)
                                ON CONFLICT(url) DO UPDATE SET
                                    status='error',
                                    checked=excluded.checked,
                                    error=excluded.error
                                """,
                                (
                                    url,
                                    url,
                                    config.now_iso(),
                                    config.now_iso(),
                                    error_kind(exc) + ":" + type(exc).__name__,
                                ),
                            )

        generate_reports(conn)
    finally:
        conn.close()

    return 1 if errors else 0
