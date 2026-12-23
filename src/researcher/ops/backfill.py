"""Concurrent historical backfill runner for baseline articles."""

from __future__ import annotations

import time
from concurrent.futures import ThreadPoolExecutor
from queue import Empty, Queue

from researcher import config
from researcher.reporting.generator import generate_reports
from researcher.sources.browser import open_browser
from researcher.sources.higgsfield import canonical_url, fetch_article
from researcher.storage.db import archive_article, connect_db

BLOCKED_URLS = ["*.mp4*", "*.webm*", "*.woff*", "*images.higgs.ai/*", "*.m3u8*"]


def _worker(queue: Queue[tuple[int, str]]) -> None:
    conn = connect_db()
    try:
        with open_browser(block_heavy_assets=False) as page:
            cdp = page.context.new_cdp_session(page)
            cdp.send("Network.enable")
            cdp.send("Network.setBlockedURLs", {"urls": BLOCKED_URLS})
            while True:
                try:
                    num, url = queue.get_nowait()
                except Empty:
                    break
                try:
                    article = fetch_article(page, url)
                    if canonical_url(page.url) != url:
                        raise ValueError("redirect " + page.url)
                    archive_article(conn, article)
                    log_entry = [
                        num,
                        "ok",
                        len(article["blocks"]),
                        sum(len(x["media"]) for x in article["blocks"]),
                    ]
                except Exception as exc:
                    msg = str(exc)[:240]
                    with conn:
                        conn.execute(
                            "UPDATE feed SET status='error', checked=?, error=? WHERE url=?",
                            (config.now_iso(), msg, url),
                        )
                    log_entry = [num, "error", msg]
                with (config.LIBRARY_DIR / "monitor" / "backfill.log").open(
                    "a", encoding="utf-8"
                ) as fh:
                    print(config.now_iso(), *log_entry, file=fh)
    finally:
        conn.close()


def run_backfill(workers: int = 4, errors_only: bool = False) -> None:
    conn = connect_db()
    batch_file = config.LIBRARY_DIR / "monitor" / "backfill.json"
    if not batch_file.exists():
        baseline = config.read_json(config.SEEDS_DIR / "baseline.json")["articles"]
        pending_urls = [
            u
            for u in baseline
            if not conn.execute("SELECT 1 FROM latest WHERE url=?", (u,)).fetchone()
        ]
        config.write_atomic(batch_file, pending_urls)

    queue: Queue[tuple[int, str]] = Queue()
    for num, url in enumerate(config.read_json(batch_file), 1):
        if errors_only and not conn.execute(
            "SELECT 1 FROM feed WHERE url=? AND status='error'", (url,)
        ).fetchone():
            continue
        if not conn.execute("SELECT 1 FROM latest WHERE url=?", (url,)).fetchone():
            queue.put((num, url))

    print("pending", queue.qsize())
    if not queue.empty():
        worker_count = min(queue.qsize(), max(1, workers))
        with ThreadPoolExecutor(max_workers=worker_count) as pool:
            futures = []
            for _ in range(worker_count):
                futures.append(pool.submit(_worker, queue))
                time.sleep(1)
            for fut in futures:
                fut.result()

    generate_reports(conn)
    print(
        [
            tuple(r)
            for r in conn.execute("SELECT status, count(*) FROM feed GROUP BY status")
        ]
    )
    conn.close()
