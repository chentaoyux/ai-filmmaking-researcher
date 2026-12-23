"""Civitai Articles (Playwright) and public REST API metadata source adapter."""

from __future__ import annotations

import json
import re
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from typing import Any, Callable

SOURCE_NAME = "civitai"
DOMAINS = ("civitai.com", "www.civitai.com")
SEED_URL = "https://civitai.com/articles"
API_BASE = "https://civitai.com/api/v1"
USER_AGENT = "ai-filmmaking-researcher/2.1 (+https://github.com/chentaoyux/ai-filmmaking-researcher)"

BLOCKED_URLS = (
    "*.woff*",
    "*.woff2*",
    "*google-analytics*",
    "*doubleclick*",
)

_ARTICLE_RE = re.compile(r"^/articles/(\d+)(?:/[^/]*)?/?$")
_IMAGE_RE = re.compile(r"^/images/(\d+)(?:/[^/]*)?/?$")
_IMAGE_URL_RE = re.compile(r"https?://(?:www\.)?civitai\.com/images/(\d+)")

# Enforce public-safe content only: PG/None/Soft or numeric level <= 2.
_SAFE_NSFW_STRINGS = {"none", "soft", "pg", "pg13", "pg-13"}


def canonical_url(url: str) -> str:
    """Normalize Civitai article/image URLs and strip mutable slugs/queries."""
    parsed = urllib.parse.urlparse(url.strip())
    host = parsed.netloc.lower()
    if parsed.scheme not in {"http", "https"} or host not in DOMAINS:
        raise ValueError(f"Unsupported Civitai URL: {url}")

    article_match = _ARTICLE_RE.match(parsed.path)
    if article_match:
        return f"https://civitai.com/articles/{article_match.group(1)}"

    image_match = _IMAGE_RE.match(parsed.path)
    if image_match:
        return f"https://civitai.com/images/{image_match.group(1)}"

    raise ValueError(
        f"Unsupported Civitai path (expected /articles/<id> or /images/<id>): {url}"
    )


def is_safe_item(item: dict[str, Any]) -> bool:
    """Enforce public-safe content gate before archiving."""
    if item.get("nsfw") is True:
        return False
    level = item.get("nsfwLevel")
    if level is None:
        return True
    if isinstance(level, bool):
        return not level
    if isinstance(level, (int, float)):
        return level <= 2
    if isinstance(level, str):
        return level.strip().lower() in _SAFE_NSFW_STRINGS
    return False


def _http_get_json(
    url: str,
    *,
    timeout: float = 15.0,
    opener: Callable[..., Any] | None = None,
) -> dict[str, Any]:
    """Fetch JSON via stdlib urllib with status codes preserved for error_kind()."""
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "application/json",
        },
    )
    open_fn = opener or urllib.request.urlopen
    try:
        with open_fn(req, timeout=timeout) as resp:
            raw = resp.read()
            payload = (
                raw.decode("utf-8") if isinstance(raw, (bytes, bytearray)) else str(raw)
            )
            return json.loads(payload)
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"HTTP {exc.code} fetching {url}: {exc.reason}") from exc
    except urllib.error.URLError as exc:
        if isinstance(exc.reason, TimeoutError):
            raise TimeoutError(f"Timed out fetching {url}") from exc
        raise ConnectionError(f"Network error fetching {url}: {exc.reason}") from exc


def extract_generation_meta(meta: dict[str, Any] | None) -> dict[str, Any]:
    """Extract prompt and reproducible generation params without fabricating missing fields."""
    if not isinstance(meta, dict):
        return {"prompt": "", "negative_prompt": "", "params": {}}

    prompt = str(meta.get("prompt") or "").strip()
    negative = str(meta.get("negativePrompt") or "").strip()

    key_map = {
        "Model": "model",
        "model": "model",
        "sampler": "sampler",
        "steps": "steps",
        "cfgScale": "cfg_scale",
        "seed": "seed",
        "Size": "size",
        "clipSkip": "clip_skip",
        "Model hash": "model_hash",
    }
    params: dict[str, Any] = {}
    for src_key, dst_key in key_map.items():
        val = meta.get(src_key)
        if val is not None and val != "" and dst_key not in params:
            params[dst_key] = val

    raw_resources = meta.get("resources") or meta.get("civitaiResources")
    if isinstance(raw_resources, list):
        cleaned_resources = []
        for res in raw_resources:
            if not isinstance(res, dict):
                continue
            entry = {
                k: res[k]
                for k in ("name", "type", "weight", "hash", "modelVersionId")
                if res.get(k) is not None
            }
            if entry:
                cleaned_resources.append(entry)
        if cleaned_resources:
            params["resources"] = cleaned_resources

    return {
        "prompt": prompt,
        "negative_prompt": negative,
        "params": params,
    }


def _meta_to_prompt_block(
    image_id: str,
    extracted: dict[str, Any],
    *,
    media_url: str = "",
) -> dict[str, Any]:
    """Convert extracted Civitai API metadata into a standard source.json block."""
    text_parts = []
    if extracted["prompt"]:
        text_parts.append(extracted["prompt"])
    if extracted["negative_prompt"]:
        text_parts.append(f"Negative prompt: {extracted['negative_prompt']}")

    media = (
        [{"type": "IMG", "url": media_url, "alt": f"civitai-image-{image_id}"}]
        if media_url
        else []
    )
    extra: dict[str, Any] = {"civitai_image_id": image_id}
    if extracted["params"]:
        extra["params"] = extracted["params"]
    if extracted["negative_prompt"]:
        extra["negative_prompt"] = extracted["negative_prompt"]

    return {
        "k": "PROMPT",
        "t": "\n".join(text_parts).strip(),
        "media": media,
        "links": [f"https://civitai.com/images/{image_id}"],
        "extra": extra,
    }


def fetch_image_metadata(
    image_id: int | str,
    *,
    opener: Callable[..., Any] | None = None,
) -> dict[str, Any]:
    """Fetch a single Civitai image's metadata via public API and map to article schema."""
    img_id = str(image_id).strip()
    query = urllib.parse.urlencode({"imageId": img_id, "nsfw": "None", "limit": 1})
    data = _http_get_json(f"{API_BASE}/images?{query}", opener=opener)
    items = data.get("items") or []
    if not items:
        raise ValueError(f"Civitai image not found or unavailable: {img_id}")

    item = items[0]
    if not is_safe_item(item):
        raise ValueError(f"Civitai image blocked by safe-content policy: {img_id}")

    extracted = extract_generation_meta(item.get("meta"))
    media_url = str(item.get("url") or "").split("#")[0]
    blocks: list[dict[str, Any]] = []

    if media_url:
        blocks.append(
            {
                "k": "MEDIA",
                "t": f"Civitai Image #{img_id} by {item.get('username') or 'unknown'}",
                "media": [
                    {
                        "type": "IMG",
                        "url": media_url,
                        "alt": f"civitai-image-{img_id}",
                    }
                ],
                "links": [f"https://civitai.com/images/{img_id}"],
            }
        )
    if extracted["prompt"] or extracted["params"]:
        blocks.append(_meta_to_prompt_block(img_id, extracted, media_url=media_url))

    if not blocks:
        raise ValueError(f"Civitai image has no usable media or metadata: {img_id}")

    title_author = item.get("username") or "unknown"
    return {
        "source": SOURCE_NAME,
        "kind": "image",
        "title": f"Civitai Image #{img_id} ({title_author})",
        "url": f"https://civitai.com/images/{img_id}",
        "author": title_author,
        "published": item.get("createdAt"),
        "blocks": blocks,
    }


def fetch_api_feed(
    *,
    limit: int = 20,
    sort: str = "Most Reactions",
    period: str = "Week",
    opener: Callable[..., Any] | None = None,
) -> list[dict[str, Any]]:
    """Discover public-safe Civitai image entries via REST API."""
    query = urllib.parse.urlencode(
        {
            "limit": max(1, min(limit, 100)),
            "sort": sort,
            "period": period,
            "nsfw": "None",
        }
    )
    data = _http_get_json(f"{API_BASE}/images?{query}", opener=opener)
    results: list[dict[str, Any]] = []
    seen: set[str] = set()
    for item in data.get("items") or []:
        if not is_safe_item(item):
            continue
        img_id = item.get("id")
        if img_id is None:
            continue
        url = f"https://civitai.com/images/{img_id}"
        if url in seen:
            continue
        seen.add(url)
        results.append(
            {
                "url": url,
                "title": f"Civitai Image #{img_id} ({item.get('username') or 'unknown'})",
                "published": item.get("createdAt"),
                "source": SOURCE_NAME,
            }
        )
    return results


def fetch_feed(page: Any, pages: int = 3) -> list[dict[str, Any]]:
    """Scroll Civitai Articles listing via Playwright and collect canonical article URLs."""
    page.goto(SEED_URL, wait_until="domcontentloaded", timeout=65000)
    page.wait_for_timeout(2000)

    for _ in range(max(1, pages)):
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        page.wait_for_timeout(1200)

    raw_items = page.evaluate(
        r"""() => Array.from(document.querySelectorAll('a[href*="/articles/"]'), a => ({
            href: a.href,
            title: (a.innerText || a.getAttribute('aria-label') || '').trim()
        }))"""
    )

    seen: set[str] = set()
    discovered: list[dict[str, Any]] = []
    for item in raw_items or []:
        href = item.get("href") or ""
        try:
            url = canonical_url(href)
        except ValueError:
            continue
        if "/articles/" not in url or url in seen:
            continue
        seen.add(url)
        discovered.append(
            {
                "url": url,
                "title": (item.get("title") or url).splitlines()[0].strip()[:200],
                "source": SOURCE_NAME,
            }
        )
    return discovered


def _enrich_article_with_image_meta(
    blocks: list[dict[str, Any]],
    *,
    opener: Callable[..., Any] | None = None,
    max_images: int = 5,
) -> list[dict[str, Any]]:
    """Find referenced /images/<id> links in article blocks and attach API metadata blocks."""
    referenced_ids: list[str] = []
    seen: set[str] = set()
    for block in blocks:
        for link in block.get("links") or []:
            match = _IMAGE_URL_RE.search(link)
            if match and match.group(1) not in seen:
                seen.add(match.group(1))
                referenced_ids.append(match.group(1))
                if len(referenced_ids) >= max_images:
                    break
        if len(referenced_ids) >= max_images:
            break

    enriched = list(blocks)
    for img_id in referenced_ids:
        try:
            meta_doc = fetch_image_metadata(img_id, opener=opener)
        except Exception:
            continue
        for blk in meta_doc["blocks"]:
            if blk.get("k") == "PROMPT":
                enriched.append(blk)
    return enriched


def fetch_article(
    page: Any,
    url: str,
    *,
    enrich_api: bool = True,
    opener: Callable[..., Any] | None = None,
) -> dict[str, Any]:
    """Fetch either a Civitai Article (Playwright) or Image (REST API) in unified schema."""
    target = canonical_url(url)

    image_match = _IMAGE_RE.match(urllib.parse.urlparse(target).path)
    if image_match:
        return fetch_image_metadata(image_match.group(1), opener=opener)

    page.goto(target, wait_until="domcontentloaded", timeout=65000)
    container = page.locator(
        "article, main .mantine-TypographyStylesProvider-root, main"
    ).first
    container.wait_for(state="attached", timeout=45000)
    page.wait_for_timeout(1500)

    if canonical_url(page.url) != target:
        raise ValueError("article redirect does not match requested source")

    title = (page.locator("h1").first.inner_text() or "").strip() or target
    blocks = container.evaluate(
        r"""root => Array.from(root.children, el => {
            const text = (el.innerText || el.textContent || '').trim();
            const links = Array.from(el.querySelectorAll('a[href]'), a => a.href)
                .filter(href => href.startsWith('https://') || href.startsWith('http://'));
            const media = Array.from(el.querySelectorAll('img, video, iframe, audio'), v => ({
                type: v.tagName,
                url: (v.src || v.currentSrc || v.querySelector('source')?.src || '').split('#')[0],
                alt: v.alt || ''
            })).filter(v => v.url.startsWith('https://'));
            const block = { k: el.tagName, t: text, media, links };
            if (el.querySelector('.mantine-Skeleton-root, img:not([src]), video:not([src])')) {
                block.warning = 'media_skeleton_detected';
            }
            return block;
        }).filter(b => b.t || b.media.length || b.warning)"""
    )

    if not blocks:
        raise ValueError(f"No content blocks extracted from Civitai article: {target}")

    if enrich_api:
        blocks = _enrich_article_with_image_meta(blocks, opener=opener)

    return {
        "source": SOURCE_NAME,
        "kind": "article",
        "title": title,
        "url": target,
        "blocks": blocks,
    }


@dataclass(frozen=True)
class CivitaiAdapter:
    name: str = SOURCE_NAME
    domains: tuple[str, ...] = DOMAINS
    blocked_urls: tuple[str, ...] = BLOCKED_URLS

    def canonical_url(self, url: str) -> str:
        return canonical_url(url)

    def fetch_feed(self, page: Any, pages: int = 3) -> list[dict[str, Any]]:
        return fetch_feed(page, pages=pages)

    def fetch_article(self, page: Any, url: str) -> dict[str, Any]:
        return fetch_article(page, url)


ADAPTER = CivitaiAdapter()
