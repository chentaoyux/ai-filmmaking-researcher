"""Targeted media link recovery for archived articles with loading warnings."""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor

from researcher import config
from researcher.sources.browser import open_browser
from researcher.storage.db import archive_article, connect_db


def _recover_batch(rows: list[dict]) -> None:
    conn = connect_db()
    try:
        with open_browser(block_heavy_assets=False) as page:
            for row in rows:
                folder = config.LIBRARY_DIR / row["folder"]
                article = config.read_json(folder / "source.json")
                targets = [
                    j for j, block in enumerate(article["blocks"]) if "warning" in block
                ]
                try:
                    page.goto(row["url"], wait_until="domcontentloaded", timeout=65000)
                    nodes = (
                        page.locator(".blog-post-reader .rde-content")
                        .first.locator(":scope > *")
                    )
                    nodes.first.wait_for(state="attached", timeout=45000)
                    page.wait_for_timeout(3500)
                    assert nodes.count() == len(article["blocks"])
                    changed = False
                    for j in targets:
                        node = nodes.nth(j)
                        node.evaluate("x=>x.scrollIntoView({block:'center'})")
                        page.wait_for_timeout(1100)
                        media = node.evaluate(
                            """x=>Array.from(x.querySelectorAll('img,video,iframe,audio'),v=>({type:v.tagName,url:(v.src||v.currentSrc||v.querySelector('source')?.src||'').split('#')[0],alt:v.alt||''})).filter(v=>v.url.startsWith('https://'))"""
                        )
                        block = article["blocks"][j]
                        if media and len(media) > len(block["media"]):
                            block["media"] = media
                            if not node.locator(
                                ".rde-asset-embed__skeleton,video:not([src]),img:not([src])"
                            ).count():
                                block.pop("warning", None)
                            changed = True
                        print(
                            row["no"],
                            j + 1,
                            len(media),
                            node.inner_text()[:40],
                            flush=True,
                        )
                    if changed:
                        archive_article(conn, article)
                except Exception as exc:
                    print(row["no"], str(exc)[:80])
    finally:
        conn.close()


def run_recover_media(workers: int = 3) -> None:
    summary_path = config.LIBRARY_DIR / "backfill-summary.json"
    if not summary_path.exists():
        raise FileNotFoundError(f"Run `audit` first to generate {summary_path}")
    rows = [
        r
        for r in config.read_json(summary_path)["items"]
        if any("媒体缺口" in flag for flag in r["flags"])
    ]
    if not rows:
        print("No articles with media gaps found.")
        return
    worker_count = min(len(rows), max(1, workers))
    batches = [rows[i::worker_count] for i in range(worker_count)]
    with ThreadPoolExecutor(max_workers=worker_count) as pool:
        list(pool.map(_recover_batch, batches))
