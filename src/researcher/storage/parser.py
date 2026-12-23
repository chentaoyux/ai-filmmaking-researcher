"""Prompt block parser and shot timeline/camera-direction extractor."""

from __future__ import annotations

import re
from typing import Any

CAMERA_DIRECTION_RULES: list[tuple[str, str]] = [
    (r"low.angle|ground.level|at water.level|on the floor", "低机位"),
    (r"close.up|macro", "特写"),
    (r"wide shot|wide,|extreme wide", "远景"),
    (r"medium shot", "中景"),
    (r"tracking|follow", "跟拍"),
    (r"whip", "甩动"),
    (r"handheld", "手持"),
    (r"locked|fixed camera", "固定"),
    (r"arc[si ]|orbit|circl", "环绕"),
    (r"above|top.down|overhead", "俯视线索"),
    (r"fisheye", "鱼眼"),
    (r"backward", "后退"),
    (r"pov", "主观视角"),
]

_TIME_TOKEN = r"((?:\d+:)?\d+(?:\.\d+)?)"
_TIMELINE_RE = re.compile(
    r"(?im)^[ \t]*(?:\[?shot\s+\d+\s*[\(—:-]\s*|\d+\s*\|\s*|\[)?"
    + _TIME_TOKEN
    + r"\s*(?:–|-|—|to)\s*"
    + _TIME_TOKEN
    + r"(?:\s*s\b)?(?=[\s\]\).,|:]|$)"
)


def parse_seconds(token: str) -> float:
    parts = token.split(":")
    return float(parts[-1]) + (60 * int(parts[0]) if len(parts) > 1 else 0)


def extract_timeline(prompt_text: str) -> list[dict[str, Any]]:
    hits = list(_TIMELINE_RE.finditer(prompt_text))
    segments: list[dict[str, Any]] = []
    for idx, match in enumerate(hits):
        end_pos = hits[idx + 1].start() if idx + 1 < len(hits) else None
        raw_desc = prompt_text[match.end() : end_pos].strip(" \n.,:|)]\t")
        desc = re.split(
            r"\n(?:\n|PART |AUDIO:|SOUND:|KEEP:|\[Maintain)", raw_desc, 1
        )[0].strip()
        tags = [
            label
            for term, label in CAMERA_DIRECTION_RULES
            if re.search(term, desc, re.I)
        ]
        segments.append(
            {
                "start": parse_seconds(match[1]),
                "end": parse_seconds(match[2]),
                "direction": tags,
                "action": desc,
            }
        )
    return segments


def parse_cases(article_data: dict[str, Any]) -> list[dict[str, Any]]:
    """Extract structured prompt cases from raw article blocks."""
    items: list[dict[str, Any]] = []
    section = ""
    title = article_data["title"]
    paras: list[str] = []
    media: list[dict[str, Any]] = []
    caption = ""

    for block in article_data["blocks"]:
        kind, text = block["k"], block["t"]
        if kind in ("H1", "H2", "H3", "H4"):
            if kind == "H2":
                section = text
            title = text
            paras = []
            media = []
            caption = ""
        if kind in ("P", "UL", "OL", "ASIDE"):
            paras.append(text)
        if block["media"]:
            media += block["media"]
            caption = text
        if kind == "PROMPT":
            params = block.get("params", {})
            items.append(
                {
                    "title": title,
                    "section": section,
                    "review": "\n\n".join(paras),
                    "media": media,
                    "caption": caption,
                    "params": params,
                    "prompt": text,
                    "timeline": extract_timeline(text),
                }
            )
            media = []
            caption = ""

    return items
