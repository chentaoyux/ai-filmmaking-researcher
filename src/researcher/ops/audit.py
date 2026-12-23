"""Library integrity audit and backfill summary generator."""

from __future__ import annotations

import hashlib
import json
import re
from collections import Counter

from researcher import config
from researcher.storage.db import connect_db
from researcher.storage.parser import parse_cases


def run_audit() -> None:
    conn = connect_db()
    assert conn.execute("PRAGMA integrity_check").fetchone()[0] == "ok"

    batch_path = config.LIBRARY_DIR / "monitor" / "backfill.json"
    # Preserve the historic order, include pending rows and every new/latest URL.
    historic = config.read_json(batch_path) if batch_path.exists() else []
    urls = list(dict.fromkeys(historic + [r[0] for r in conn.execute(
        "SELECT url FROM feed UNION SELECT url FROM latest ORDER BY url"
    )]))

    rows: list[dict] = []
    counts: Counter = Counter()

    for idx, url in enumerate(urls, 1):
        row = conn.execute("SELECT * FROM latest WHERE url=?", (url,)).fetchone()
        if not row:
            print("pending", idx)
            continue

        folder = config.LIBRARY_DIR / row["folder"]
        article = config.read_json(folder / "source.json")
        blocks = article["blocks"]
        cases = config.read_json(folder / "cases.json")

        assert article["url"] == url
        digest = hashlib.sha256(
            json.dumps(article, sort_keys=True, ensure_ascii=False).encode()
        ).hexdigest()
        assert digest == row["digest"]
        parser_path = folder / "parser.json"
        version = config.read_json(parser_path)["version"] if parser_path.exists() else 1
        assert cases == parse_cases(article, version)
        reparsed = parse_cases(article)
        parser_delta = sum(a["timeline"] != b["timeline"] for a, b in zip(cases, reparsed, strict=True))
        assert (
            len(cases)
            == conn.execute(
                "SELECT count(*) FROM cases WHERE version=?", (row["id"],)
            ).fetchone()[0]
        )
        assert len(cases) == len(list((folder / "prompts").glob("*.txt")))

        article_md = (folder / "article.md").read_text(encoding="utf-8")
        assert all(
            x["t"].replace("\r\n", "\n").replace("\r", "\n") in article_md
            for x in blocks
            if x["k"] != "HR"
        ), idx

        media = [m for x in blocks for m in x["media"]]
        types = Counter(m["type"] for m in media)
        prompts = [(j, x) for j, x in enumerate(blocks, 1) if x["k"] == "PROMPT"]
        other = [
            (j, x)
            for j, x in enumerate(blocks, 1)
            if x["k"] == "CODE"
            or (
                re.search(
                    r"(?im)^\s*(?:image |video |negative )?prompt\s*(?:\d+)?\s*[:：]",
                    x["t"],
                )
                and x["k"] != "PROMPT"
            )
        ]
        warn = [str(j) for j, x in enumerate(blocks, 1) if x.get("warning")]
        diff = [str(n) for n, (_, x) in enumerate(prompts, 1) if x.get("displayed")]
        unknown = sum(not x["params"] for _, x in prompts)
        timeline_count = sum(len(v["timeline"]) for v in cases)
        body_chars = sum(len(x["t"]) for x in blocks)
        title = row["title"].replace("|", "／").replace("\n", " ")

        flags: list[str] = []
        if parser_delta:
            flags.append(f"新版解析差异 {parser_delta}")
        if warn:
            flags.append("媒体缺口 " + ",".join(warn))
        if diff:
            flags.append("双版本 " + ",".join(diff))
        if other:
            flags.append("正文候选 " + str(len(other)))
        if not cases:
            flags.append("无标准提示词块")
        if not title or "Higgsfield |" in title or title == "Higgsfield":
            flags.append("标题待查")

        models = Counter(
            v["params"].get("videoModel") or v["params"].get("imageModel") or "未知"
            for v in cases
        )
        author = url.split("/")[3]
        lines = [
            f"# 采集初筛 · {title}",
            f"[{author} 原文]({url}) · [正文](article.md) · [数据](source.json)",
            f'共 {len(blocks)} 个正文块，{len(cases)} 个标准提示词，{types["VIDEO"]} 个视频引用，{types["IMG"]} 个图片引用。未逐帧审片。正文块编号从 1 起。',
        ]
        if models:
            lines.append(
                "复用链接中的模型及组数　"
                + "、".join(f"{k} × {v}" for k, v in models.items())
            )
        if warn:
            lines.append("媒体未完全加载，请回原文查看正文块 " + ",".join(warn))
        if other:
            lines.append(
                "疑似行内提示词或代码，保留在正文块 "
                + ", ".join(str(j) for j, _ in other)
                + "。未计入标准提示词。"
            )
        for j, x in other:
            config.write_atomic(folder / f"candidates/{j:03}.txt", x["t"])
            lines.append(
                f"- [正文候选 {j}](candidates/{j:03}.txt) · {x['k']} · {len(x['t'])} 字符"
            )
        if cases:
            lines.append(
                "## 提示词核对\n\n双版本代表页面展示文本与复用链接存在差异。以下时间为提示词设计值。"
            )
        for n, ((j, x), v) in enumerate(zip(prompts, cases, strict=True), 1):
            assert (folder / f"prompts/{n:02}.txt").read_text(encoding="utf-8").replace("\r\n", "\n") == x["t"].replace("\r\n", "\n")
            ref = f"[第 {n} 组](prompts/{n:02}.txt) · 正文块 {j}"
            if x.get("displayed"):
                config.write_atomic(folder / f"display/{n:02}.txt", x["displayed"])
                ref += f" · [页面展示版](display/{n:02}.txt)"
            if x.get("params"):
                ref += " · " + " / ".join(
                    str(x["params"][k])
                    for k in (
                        "videoModel",
                        "imageModel",
                        "aspectRatio",
                        "aspect_ratio",
                        "resolution",
                    )
                    if k in x["params"]
                )
                if "duration" in x["params"]:
                    ref += f" · {x['params']['duration']} 秒"
            else:
                ref += " · 未提取到复用参数"
            if v["timeline"]:
                intervals = v["timeline"]
                if intervals[0]["start"] != 0:
                    flags.append(f"非零起点 {n}")
                if any(a["end"] != b["start"] for a,b in zip(intervals, intervals[1:])):
                    flags.append(f"时间轴间隔/重叠 {n}")
                if any(a["start"] >= a["end"] for a in intervals):
                    flags.append(f"时间轴非法区间 {n}")
                end = v["timeline"][-1]["end"]
                ref += f" · {len(v['timeline'])} 段，止于 {end:g} 秒"
                if str(v["params"].get("duration", "")).isdigit() and end != int(
                    v["params"]["duration"]
                ):
                    flags.append(f"时长待核 {n}")
                    ref += "，与复用时长不同"
            lines.append("- " + ref)

        config.write_atomic(folder / "check.md", "\n\n".join(lines))
        rows.append(
            {
                "no": idx,
                "title": title,
                "author": author,
                "url": url,
                "folder": row["folder"],
                "candidates": len(other),
                "dual": len(diff),
                "characters": body_chars,
                "prompts": len(cases),
                "videos": types["VIDEO"],
                "images": types["IMG"],
                "timeline": timeline_count,
                "flags": flags,
            }
        )
        counts.update(
            articles=1,
            prompts=len(cases),
            with_prompts=int(bool(cases)),
            unknown_params=unknown,
            videos=types["VIDEO"],
            images=types["IMG"],
            audio=types["AUDIO"],
            timeline=timeline_count,
            dual=len(diff),
            warning_blocks=len(warn),
            warning_articles=int(bool(warn)),
            candidates=len(other),
            characters=body_chars,
            parser_delta=parser_delta,
        )

    config.write_atomic(
        config.LIBRARY_DIR / "backfill-summary.json",
        {"counts": counts, "items": rows},
    )
    summary_lines = [
        "# Higgsfield · 全库采集清单",
        f"本批归档 {len(rows)} / {len(urls)} 篇。{counts['with_prompts']} 篇含标准提示词，共 {counts['prompts']} 组。视频与图片按正文引用计数，保留在线地址。",
        "双版本保留页面显示文本和复用文本。正文候选含代码块和行内提示标记，未计入标准提示词。媒体缺口后的数字指正文块序号。",
        "|序号|原文归档|提示词|视频|图片|核对记录|",
        "|---:|---|---:|---:|---:|---|",
    ]
    for r in rows:
        flag = "、".join(r["flags"]) or "查看"
        summary_lines.append(
            f"|{r['no']}|[{r['title']}]({r['folder']}/article.md)|{r['prompts']}|{r['videos']}|{r['images']}|[{flag}]({r['folder']}/check.md)|"
        )
    config.write_atomic(
        config.LIBRARY_DIR / "backfill.md",
        "\n".join(summary_lines[:2] + ["", ""] + summary_lines[2:3] + [""] + summary_lines[3:]),
    )

    for r in rows:
        folder = config.LIBRARY_DIR / r["folder"]
        for rel in re.findall(
            r"\]\(([^)]+)\)", (folder / "check.md").read_text(encoding="utf-8")
        ):
            if not rel.startswith("https://"):
                assert (folder / rel).is_file(), rel

    print(counts)
    flagged = [
        (r["no"], r["flags"][:1])
        for r in rows
        if any("缺口" in s or "标题" in s for s in r["flags"])
    ]
    print("flagged:", flagged)
    conn.close()
