"""SQLite storage, versioned archiving, and full-text search for the library."""

from __future__ import annotations

import hashlib
import json
import re
import sqlite3
from pathlib import Path
from typing import Any

from researcher import config
from researcher.sources.higgsfield import SEED_URL, canonical_url
from researcher.storage.parser import PARSER_VERSION, parse_cases

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS feed(
    url TEXT PRIMARY KEY,
    title TEXT,
    first_seen TEXT,
    last_seen TEXT,
    status TEXT,
    checked TEXT,
    error TEXT
);
CREATE TABLE IF NOT EXISTS versions(
    id INTEGER PRIMARY KEY,
    url TEXT,
    digest TEXT,
    stamp TEXT,
    folder TEXT,
    title TEXT
);
CREATE TABLE IF NOT EXISTS cases(
    version INTEGER,
    n INTEGER,
    title TEXT,
    section TEXT,
    prompt TEXT,
    params TEXT,
    review TEXT,
    timeline TEXT,
    PRIMARY KEY(version, n)
);
CREATE VIEW IF NOT EXISTS latest AS
    SELECT * FROM versions
    WHERE id IN (SELECT max(id) FROM versions GROUP BY url);
"""


def connect_db(library_dir: Path | None = None) -> sqlite3.Connection:
    dest = library_dir or config.LIBRARY_DIR
    dest.mkdir(exist_ok=True, parents=True)
    conn = sqlite3.connect(dest / "research.sqlite", timeout=30)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA_SQL)
    return conn


def discover_articles(
    conn: sqlite3.Connection,
    data: dict[str, Any],
    library_dir: Path | None = None,
) -> list[str]:
    dest = library_dir or config.LIBRARY_DIR
    stamp = config.now_iso()
    first_run = not conn.execute(
        "SELECT 1 FROM feed WHERE last_seen IS NOT NULL"
    ).fetchone()
    newly_seen: list[str] = []

    with conn:
        for raw_url, title in data["articles"].items():
            url = canonical_url(raw_url)
            if not conn.execute("SELECT 1 FROM feed WHERE url=?", (url,)).fetchone():
                newly_seen.append(url)
            conn.execute(
                """
                INSERT INTO feed VALUES(?,?,?,?,?,NULL,NULL)
                ON CONFLICT(url) DO UPDATE SET
                    last_seen=excluded.last_seen,
                    title=excluded.title
                """,
                (url, title, stamp, stamp, "baseline" if first_run else "new"),
            )

    config.write_atomic(
        dest / "monitor" / f"{stamp[:10]}.json",
        {
            "time": stamp,
            "baseline": first_run,
            "seen": len(data["articles"]),
            "first_seen": newly_seen,
            **data,
        },
    )
    print(
        "baseline" if first_run else "scan",
        len(data["articles"]),
        "first seen",
        len(newly_seen),
    )
    return newly_seen


def archive_article(
    conn: sqlite3.Connection,
    article_data: dict[str, Any],
    library_dir: Path | None = None,
) -> str:
    dest_root = library_dir or config.LIBRARY_DIR
    url = canonical_url(article_data["url"])
    items = parse_cases(article_data)
    digest = hashlib.sha256(
        json.dumps(article_data, sort_keys=True, ensure_ascii=False).encode()
    ).hexdigest()
    prev = conn.execute("SELECT * FROM latest WHERE url=?", (url,)).fetchone()
    stamp = config.now_iso()
    status = "unchanged"

    if not prev or prev["digest"] != digest:
        if prev:
            prev_cases = conn.execute(
                "SELECT count(*) FROM cases WHERE version=?", (prev["id"],)
            ).fetchone()[0]
            previous_blocks = config.read_json(dest_root / prev["folder"] / "source.json")["blocks"]
            prev_blocks = len(previous_blocks)
            prev_chars = sum(len(b["t"]) for b in previous_blocks)
            new_chars = sum(len(b["t"]) for b in article_data["blocks"])
            if (len(items) < prev_cases or len(article_data["blocks"]) < prev_blocks * 0.65
                    or new_chars < prev_chars * 0.65):
                config.write_atomic(dest_root / "review" / f"{digest}.json", article_data)
                raise ValueError("正文或提示词减少，已隔离待复核")

        if url == SEED_URL and len(items) != 12:
            raise ValueError("seed count")

        folder = (
            hashlib.sha256(url.encode()).hexdigest()[:12]
            + "/"
            + stamp.replace(":", "")
            + "-"
            + digest[:10]
        )
        dest = dest_root / folder
        config.write_atomic(dest / "source.json", article_data)
        config.write_atomic(dest / "cases.json", items)
        config.write_atomic(dest / "parser.json", {"version": PARSER_VERSION})

        md_lines = ["# " + article_data["title"], url]
        prompt_idx = 0
        for block in article_data["blocks"]:
            kind, text = block["k"], block["t"]
            if kind == "PROMPT":
                prompt_idx += 1
                config.write_atomic(dest / f"prompts/{prompt_idx:02}.txt", text)
                md_lines.append("~~~text\n" + text + "\n~~~")
            else:
                prefix = (
                    ("#" * int(kind[1]) + " ")
                    if re.fullmatch(r"H[1-6]", kind)
                    else ("---" if kind == "HR" else "")
                )
                md_lines.append(prefix + text)
            md_lines.extend(f"[{v['type']}](<{v['url']}>)" for v in block["media"])
            md_lines.extend(
                "<" + u + ">" for u in block["links"] if u.startswith("https://")
            )
        config.write_atomic(dest / "article.md", "\n\n".join(md_lines))

        with conn:
            vid = conn.execute(
                "INSERT INTO versions(url,digest,stamp,folder,title) VALUES(?,?,?,?,?)",
                (url, digest, stamp, folder, article_data["title"]),
            ).lastrowid
            for idx, item in enumerate(items, 1):
                conn.execute(
                    "INSERT INTO cases VALUES(?,?,?,?,?,?,?,?)",
                    (
                        vid,
                        idx,
                        item["title"],
                        item["section"],
                        item["prompt"],
                        json.dumps(item["params"], ensure_ascii=False),
                        item["review"],
                        json.dumps(item["timeline"], ensure_ascii=False),
                    ),
                )
        status = "updated" if prev else "archived"
        print(status, article_data["title"], len(items))
    else:
        print("unchanged", article_data["title"])

    with conn:
        conn.execute(
            """
            INSERT INTO feed VALUES(?,?,?,NULL,'saved',?,NULL)
            ON CONFLICT(url) DO UPDATE SET
                checked=excluded.checked,
                status='saved',
                error=NULL
            """,
            (url, article_data["title"], stamp, stamp),
        )
    return status


def search_library(
    conn: sqlite3.Connection,
    keyword: str,
    library_dir: Path | None = None,
) -> list[tuple[Path, int, str]]:
    """Search archived article.md, notes.md, and analysis.md across latest versions."""
    dest_root = library_dir or config.LIBRARY_DIR
    needle = (keyword or "").casefold()
    hits: list[tuple[Path, int, str]] = []
    for row in conn.execute("SELECT title, folder FROM latest"):
        folder = dest_root / row["folder"]
        for doc_name in ("article.md", "notes.md", "analysis.md"):
            doc_path = folder / doc_name
            if doc_path.exists():
                for line_no, line in enumerate(
                    doc_path.read_text(encoding="utf-8").splitlines(), 1
                ):
                    if needle in line.casefold():
                        hits.append((doc_path, line_no, line[:110]))
    return hits
