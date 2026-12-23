"""Generate library/index.md, library/weekly.md, daily snapshots, and notes.md."""

from __future__ import annotations

import os
import re
import sqlite3
from datetime import datetime, timedelta
from pathlib import Path
from urllib.parse import quote

from researcher import config
from researcher.sources.higgsfield import SEED_URL

STATUS_LABELS = {
    "baseline": "基线待采集",
    "new": "首次发现待采集",
    "saved": "已归档",
    "error": "采集异常",
}


def generate_reports(
    conn: sqlite3.Connection,
    library_dir: Path | None = None,
) -> None:
    dest_root = library_dir or config.LIBRARY_DIR
    index = [
        "# AI Filmmaking Researcher · 知识库索引",
        "[近七日周报](weekly.md) · [方法库与技能建议](../research/methods.md) · [技能台账](../skills/registry.json)",
    ]
    if (dest_root / "backfill.md").exists():
        index.append("[首批增量采集清单与核对记录](backfill.md)")

    today = config.now_iso()[:10]
    weekly = [
        "# AI 影视制作周报 · Higgsfield 研究资料",
        f"{today} · 按本地入库时间滚动七日，非原文发表时间。",
    ]
    for status, count in conn.execute("SELECT status, count(*) FROM feed GROUP BY status"):
        label = STATUS_LABELS.get(status, status)
        weekly.append(f"- {label} · {count} 篇")

    sample_path = config.SEEDS_DIR / "sample.json"
    reviews_path = config.SEEDS_DIR / "reviews.json"
    sample_data = config.read_json(sample_path) if sample_path.exists() else None
    reviews_data = config.read_json(reviews_path) if reviews_path.exists() else {}
    manifest_path = config.LEGACY_ARCHIVE_DIR / "manifest.json"
    legacy_manifest = (
        config.read_json(manifest_path)["items"] if manifest_path.exists() else None
    )

    cutoff = (datetime.now().astimezone() - timedelta(days=7)).isoformat()

    for row in conn.execute("SELECT * FROM latest ORDER BY id DESC"):
        folder = dest_root / row["folder"]
        items = config.read_json(folder / "cases.json")
        is_seed = (
            row["url"] == SEED_URL
            and sample_data is not None
            and config.read_json(folder / "source.json") == sample_data
        )
        reviews = reviews_data if is_seed else {}
        link = f"## [{row['title']}]({row['folder']}/notes.md) · {len(items)} 组"
        index.append(link)

        recent = row["stamp"] >= cutoff
        if recent:
            weekly.append(link)

        lines = [
            "# " + row["title"],
            f"[在线原文]({row['url']}) · [归档正文](article.md) · [结构化数据](cases.json)",
            "以下时间轴、动作和运镜来自提示词。标签由关键词辅助提取，未做逐帧鉴定。参数来自 Recreate 链接，未提供的参考图或种子均为未知。",
        ]
        if (folder / "check.md").exists():
            lines.append("[采集核对记录、展示版本与正文候选](check.md)")
        if (folder / "analysis.md").exists():
            lines.append("[中文研读](analysis.md)")
        elif not is_seed:
            lines.append("中文研读待补充。")

        for idx, case in enumerate(items, 1):
            params = case["params"]
            shots = case["timeline"]
            title = case["title"]
            desc = (
                f"{idx:02} · "
                + (case["section"] + " / " if case["section"] != title else "")
                + title
            )
            index.append(f"- [{desc}]({row['folder']}/prompts/{idx:02}.txt)")
            model = params.get("videoModel", params.get("imageModel", "模型未标明"))
            ratio = params.get("aspectRatio", params.get("aspect_ratio", "画幅未知"))
            lines += [
                "## " + desc,
                f"[提示词](prompts/{idx:02}.txt) · {model} · {ratio} · 链接时长 {params.get('duration', '未知')} 秒 · 页面 {case['caption'] or '无时长标注'} · 分辨率 {params.get('resolution', '未知')}",
            ]
            if not is_seed:
                lines.extend(f"[{m['type']}](<{m['url']}>)" for m in case["media"])
            if is_seed and legacy_manifest and idx - 1 < len(legacy_manifest):
                src = legacy_manifest[idx - 1]
                if case["media"] and src["url"] == case["media"][0]["url"]:
                    rel_video = os.path.relpath(
                        config.LEGACY_ARCHIVE_DIR / src["video"], folder
                    ).replace("\\", "/")
                    lines.append(f"[本地原片]({quote(rel_video)})")
            if title in reviews:
                good, bad, use = reviews[title]
                lines.extend(
                    [
                        "**作者肯定**　" + good,
                        "**作者反馈**　" + bad,
                        "**研究建议**　" + use,
                    ]
                )
                if recent:
                    weekly.append(f"- **{title}**　{bad} 可试做法：{use}")
            lines.append(case["review"])
            if shots:
                lines.append(
                    f"提示词共 {len(shots)} 个时间段，止于 {shots[-1]['end']:g} 秒。"
                )
                if (
                    re.match(r"^\d+ seconds", case["caption"])
                    and case["caption"].split(" ")[0] != str(params.get("duration"))
                    and case["caption"]
                    and params.get("duration")
                ):
                    lines.append("⚠ 页面时长与复用参数不一致，需核对原视频。")
                lines.extend(
                    f"- **{s['start']:g}–{s['end']:g}s**　{' / '.join(s['direction'])}　{s['action']}"
                    for s in shots
                )

        config.write_atomic(folder / "notes.md", "\n\n".join(lines))
        if recent and (folder / "analysis.md").exists():
            weekly.append((folder / "analysis.md").read_text(encoding="utf-8"))
        if recent and not is_seed and not (folder / "analysis.md").exists():
            weekly.append("待研读，暂不归纳结论。")

    weekly.append("[方法库与技能升级建议](../research/methods.md)")
    for name, doc in [("index", index), ("weekly", weekly)]:
        config.write_atomic(dest_root / f"{name}.md", "\n\n".join(doc))
    config.write_atomic(
        dest_root / "reports" / f"{today}.md",
        re.sub(r"\]\((?!https?://)", "](../", "\n\n".join(weekly)),
    )
