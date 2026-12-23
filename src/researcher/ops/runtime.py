"""Local runtime checks, exclusive writer runs and bounded transient retries."""
from __future__ import annotations

import json
import os
import sqlite3
import sys
import time
import uuid
from contextlib import contextmanager
from importlib.metadata import version
from pathlib import Path

from researcher import config


def error_kind(exc: BaseException) -> str:
    message = str(exc).lower()
    if isinstance(exc, ValueError):
        return "review_required"
    if any(word in message for word in ("403", "401", "forbidden", "access denied", "captcha")):
        return "access_blocked"
    if any(word in message for word in ("timeout", "timed out", "err_connection_reset", "econnreset", "429", "502", "503", "504")) or isinstance(exc, (TimeoutError, ConnectionError)):
        return "transient"
    return "runtime_error"


def retry_transient(operation, *, attempts: int = 3, delay: float = 1.0, sleep=time.sleep):
    for count in range(attempts):
        try:
            return operation()
        except Exception as exc:
            if error_kind(exc) != "transient" or count + 1 == attempts:
                raise
            sleep(delay * 2 ** count)


@contextmanager
def writer_run(command: str, library_dir: Path | None = None):
    root = library_dir or config.LIBRARY_DIR
    monitor = root / "monitor"
    monitor.mkdir(parents=True, exist_ok=True)
    lock = monitor / ".writer.lock"
    run_id = uuid.uuid4().hex
    meta = {"run_id": run_id, "command": command, "pid": os.getpid(), "started": config.now_iso()}
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as exc:
        raise RuntimeError(f"Another writer or stale lock exists: {lock}. Verify the prior process ended before removing the lock.") from exc
    with os.fdopen(fd, "w", encoding="utf-8") as stream:
        json.dump(meta, stream)
    result = {**meta, "status": "running"}
    try:
        yield result
        result.setdefault("exit_code", 0)
        result["status"] = "ok" if result["exit_code"] == 0 else "partial_failure"
    except BaseException as exc:
        result.update(status="failed", error_kind=error_kind(exc), exception_type=type(exc).__name__)
        raise
    finally:
        result["finished"] = config.now_iso()
        try:
            with (monitor / "runs.jsonl").open("a", encoding="utf-8") as stream:
                stream.write(json.dumps(result, ensure_ascii=False) + "\n")
        finally:
            lock.unlink(missing_ok=True)


def doctor(require_browser: bool = False) -> int:
    print("Python:", sys.version.split()[0])
    print("Project:", version("ai-filmmaking-researcher"))
    print("Playwright:", version("playwright"), "PyYAML:", version("PyYAML"))
    print("Database:", config.LIBRARY_DIR / "research.sqlite")
    try:
        with sqlite3.connect((config.LIBRARY_DIR / "research.sqlite").resolve().as_uri() + "?mode=ro", uri=True) as conn:
            ok = conn.execute("PRAGMA quick_check").fetchone()[0] == "ok"
    except sqlite3.Error:
        ok = False
    print("Database check:", "PASS" if ok else "FAIL")
    print("Writer lock:", "PRESENT" if (config.LIBRARY_DIR / "monitor/.writer.lock").exists() else "none")
    browser_ok = False
    try:
        from researcher.sources.browser import open_browser
        with open_browser() as page:
            page.set_content("<h1>Local smoke test</h1>")
            browser_ok = page.locator("h1").inner_text() == "Local smoke test"
    except Exception as exc:
        print("Browser:", "UNAVAILABLE", type(exc).__name__)
        print("Run playwright install chromium in this environment; online commands require a real browser.")
    else:
        print("Browser smoke:", "PASS" if browser_ok else "FAIL")
    return 0 if ok and (browser_ok or not require_browser) else 1
