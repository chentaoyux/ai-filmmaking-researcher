"""Re-fetch media warnings without merging evidence from different article revisions."""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy

from researcher import config
from researcher.ops.runtime import retry_transient, error_kind
from researcher.sources.browser import open_browser
from researcher.sources.higgsfield import fetch_article
from researcher.storage.db import archive_article, connect_db


def merge_media(original: dict, fresh: dict) -> tuple[dict, bool]:
    """Only replace media for the same stable content blocks; never guess alignment."""
    def identity(article):
        return {**article, "blocks": [
            {k: v for k, v in b.items() if k not in {"media", "warning"}}
            for b in article["blocks"]
        ]}
    if identity(original) != identity(fresh):
        raise ValueError("Article content changed; use fetch to archive a distinct revision")
    result = deepcopy(original)
    changed = False
    for old, new in zip(result["blocks"], fresh["blocks"], strict=True):
        if not old.get("warning"):
            continue
        before = {(m["type"], m["url"]) for m in old["media"]}
        after = {(m["type"], m["url"]) for m in new["media"]}
        # Do not replace known links or clear warnings just because some media loaded.
        if before <= after and (before < after or (after and not new.get("warning"))):
            old["media"] = new["media"]
            if not new.get("warning"):
                old.pop("warning", None)
            changed = True
    return result, changed


def _recover_batch(rows: list[dict]) -> int:
    failures = 0
    conn = connect_db()
    try:
        with open_browser(block_heavy_assets=False) as page:
            for row in rows:
                try:
                    current = conn.execute("SELECT * FROM latest WHERE url=?", (row["url"],)).fetchone()
                    article = config.read_json(config.LIBRARY_DIR / current["folder"] / "source.json")
                    fresh = retry_transient(lambda: fetch_article(page, row["url"]))
                    merged, changed = merge_media(article, fresh)
                    if changed:
                        archive_article(conn, merged)
                    unresolved = any(b.get("warning") for b in merged["blocks"])
                    failures += int(unresolved)
                    print(row["url"], "unresolved" if unresolved else "recovered")
                except Exception as exc:
                    failures += 1
                    print(row["url"], error_kind(exc), type(exc).__name__)
    finally:
        conn.close()
    return failures


def run_recover_media(workers: int = 3) -> int:
    conn = connect_db()
    try:
        rows = [dict(r) for r in conn.execute("SELECT * FROM latest") if any(
            b.get("warning") for b in config.read_json(config.LIBRARY_DIR / r["folder"] / "source.json")["blocks"]
        )]
    finally:
        conn.close()
    if not rows:
        print("No articles with media gaps found.")
        return 0
    worker_count = min(len(rows), max(1, workers))
    with ThreadPoolExecutor(max_workers=worker_count) as pool:
        failures = sum(pool.map(_recover_batch, [rows[i::worker_count] for i in range(worker_count)]))
    return int(bool(failures))
