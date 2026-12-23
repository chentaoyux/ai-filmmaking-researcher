"""Verification checks against the benchmark seed article and local video archive."""

from __future__ import annotations

import sqlite3

from researcher import config
from researcher.sources.higgsfield import SEED_URL


def verify_seed(conn: sqlite3.Connection) -> None:
    row = conn.execute("SELECT * FROM latest WHERE url=?", (SEED_URL,)).fetchone()
    assert row, f"Seed article not found in library: {SEED_URL}"
    folder = config.LIBRARY_DIR / row["folder"]
    items = config.read_json(folder / "cases.json")

    assert len(items) == 12 and len(list((folder / "prompts").glob("*.txt"))) == 12

    manifest_path = config.LEGACY_ARCHIVE_DIR / "manifest.json"
    old_items = (
        config.read_json(manifest_path)["items"] if manifest_path.exists() else None
    )

    for idx, case in enumerate(items, 1):
        assert case["review"] and case["params"]["videoModel"] == "kling_4_5_preview"
        if old_items:
            old = old_items[idx - 1]
            assert case["title"] == old["title"]
            assert (config.LEGACY_ARCHIVE_DIR / old["txt"]).read_bytes() == (
                folder / f"prompts/{idx:02}.txt"
            ).read_bytes()
            assert (
                case["media"][0]["url"] == old["url"]
                and (config.LEGACY_ARCHIVE_DIR / old["video"]).stat().st_size > 100000
            )
        timeline = case["timeline"]
        assert timeline[0]["start"] == 0 and timeline[-1]["end"] == int(
            case["params"]["duration"]
        )
        assert all(seg["start"] < seg["end"] and seg["action"] for seg in timeline)
        assert all(
            a["end"] == b["start"] for a, b in zip(timeline, timeline[1:])
        ), case["title"]

    assert (
        len(items[9]["timeline"]) == 7
        and "0:18" in items[9]["review"]
        and "0:29" in items[9]["review"]
    )
    assert conn.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
    total_intervals = sum(len(v["timeline"]) for v in items)
    mode = "with local video archive" if old_items else "metadata/timeline only"
    print(
        f"PASS ({mode}): 12 prompts, 12 reviews, {total_intervals} timeline intervals"
    )
