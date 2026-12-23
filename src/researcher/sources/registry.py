"""Source adapter protocol and URL/name routing registry."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Protocol
from urllib.parse import urlparse

from researcher.sources import civitai, higgsfield


class SourceAdapter(Protocol):
    name: str
    domains: tuple[str, ...]
    blocked_urls: tuple[str, ...]

    def canonical_url(self, url: str) -> str: ...
    def fetch_feed(self, page: Any, pages: int = 3) -> list[dict[str, Any]]: ...
    def fetch_article(self, page: Any, url: str) -> dict[str, Any]: ...


@dataclass(frozen=True)
class _FunctionAdapter:
    name: str
    domains: tuple[str, ...]
    blocked_urls: tuple[str, ...]
    _canonical_url: Callable[[str], str]
    _fetch_feed: Callable[[Any, int], list[dict[str, Any]]]
    _fetch_article: Callable[[Any, str], dict[str, Any]]

    def canonical_url(self, url: str) -> str:
        return self._canonical_url(url)

    def fetch_feed(self, page: Any, pages: int = 3) -> list[dict[str, Any]]:
        return self._fetch_feed(page, pages)

    def fetch_article(self, page: Any, url: str) -> dict[str, Any]:
        return self._fetch_article(page, url)


HIGGSFIELD_ADAPTER = _FunctionAdapter(
    name="higgsfield",
    domains=("higgsfield.ai", "www.higgsfield.ai"),
    blocked_urls=("*.mp4*", "*.webm*", "*.woff*", "*images.higgs.ai/*", "*.m3u8*"),
    _canonical_url=higgsfield.canonical_url,
    _fetch_feed=higgsfield.fetch_feed,
    _fetch_article=higgsfield.fetch_article,
)

ADAPTERS: dict[str, SourceAdapter] = {
    "higgsfield": HIGGSFIELD_ADAPTER,
    "civitai": civitai.ADAPTER,
}


def list_sources() -> list[str]:
    return sorted(ADAPTERS.keys())


def resolve_source(name_or_url: str) -> SourceAdapter:
    """Resolve an adapter by registered name or by URL hostname."""
    key = name_or_url.strip().lower()
    if key in ADAPTERS:
        return ADAPTERS[key]

    host = urlparse(name_or_url.strip()).netloc.lower()
    for adapter in ADAPTERS.values():
        if any(host == d or host.endswith("." + d) for d in adapter.domains):
            return adapter

    raise ValueError(f"Unsupported source or domain: {name_or_url}")


def canonical_url(url: str) -> str:
    """Normalize a URL using whichever registered source owns its domain."""
    return resolve_source(url).canonical_url(url)
