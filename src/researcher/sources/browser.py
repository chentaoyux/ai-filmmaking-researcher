"""Lazy-loaded Playwright browser context manager (cross-platform)."""

from __future__ import annotations

from contextlib import contextmanager
from pathlib import Path
from typing import Iterator


@contextmanager
def open_browser(block_heavy_assets: bool = True) -> Iterator[object]:
    """Launch a headless Chromium page.

    Playwright is imported lazily so offline commands (search, report, audit,
    skills, unit tests) run without requiring Playwright to be installed.
    """
    from playwright.sync_api import sync_playwright

    with sync_playwright() as pw:
        win_binaries = sorted(
            (Path.home() / "AppData/Local/ms-playwright").glob(
                "chromium_headless_shell-*/**/chrome-headless-shell.exe"
            )
        )
        executable = str(win_binaries[-1]) if win_binaries else None
        browser = pw.chromium.launch(executable_path=executable)
        try:
            page = browser.new_page(locale="en-US")
            if block_heavy_assets:
                page.route(
                    "**/*",
                    lambda r: (
                        r.abort()
                        if r.request.resource_type in ("media", "font")
                        else r.continue_()
                    ),
                )
            yield page
        finally:
            browser.close()
