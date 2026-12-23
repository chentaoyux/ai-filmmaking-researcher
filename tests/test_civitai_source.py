from __future__ import annotations

import copy
import io
import json
import unittest
import urllib.error
from typing import Any

from researcher.ops.recover import merge_media
from researcher.ops.runtime import error_kind
from researcher.sources import civitai
from researcher.sources.registry import (
    canonical_url as route_canonical_url,
    list_sources,
    resolve_source,
)


class _FakeHTTPResponse:
    def __init__(self, payload: dict[str, Any]):
        self._raw = json.dumps(payload).encode("utf-8")

    def read(self) -> bytes:
        return self._raw

    def __enter__(self) -> _FakeHTTPResponse:
        return self

    def __exit__(self, *args: Any) -> None:
        return None


class _FakeLocator:
    def __init__(self, *, text: str = "", eval_result: Any = None):
        self._text = text
        self._eval_result = eval_result
        self.first = self

    def wait_for(self, **kwargs: Any) -> None:
        return None

    def inner_text(self) -> str:
        return self._text

    def evaluate(self, script: str) -> Any:
        return copy.deepcopy(self._eval_result)


class _FakePage:
    def __init__(
        self,
        *,
        final_url: str,
        title: str,
        blocks: list[dict[str, Any]],
        feed_links: list[dict[str, str]] | None = None,
    ):
        self.url = final_url
        self._title = title
        self._blocks = blocks
        self._feed_links = feed_links or []

    def goto(self, url: str, **kwargs: Any) -> None:
        return None

    def wait_for_timeout(self, ms: int) -> None:
        return None

    def evaluate(self, script: str) -> Any:
        if "scrollTo" in script:
            return None
        return copy.deepcopy(self._feed_links)

    def locator(self, selector: str) -> _FakeLocator:
        if selector == "h1":
            return _FakeLocator(text=self._title)
        return _FakeLocator(eval_result=self._blocks)


class CivitaiSourceTests(unittest.TestCase):
    def test_canonical_url_normalization(self) -> None:
        self.assertEqual(
            civitai.canonical_url(
                "https://www.civitai.com/articles/12345/wan-2-1-guide?ref=feed#top"
            ),
            "https://civitai.com/articles/12345",
        )
        self.assertEqual(
            civitai.canonical_url("https://civitai.com/images/987654?modelVersionId=42"),
            "https://civitai.com/images/987654",
        )
        with self.assertRaises(ValueError):
            civitai.canonical_url("https://example.com/articles/12345")
        with self.assertRaises(ValueError):
            civitai.canonical_url("https://civitai.com/models/9999")

    def test_registry_routing(self) -> None:
        self.assertEqual(list_sources(), ["civitai", "higgsfield"])
        self.assertEqual(resolve_source("higgsfield").name, "higgsfield")
        self.assertEqual(resolve_source("civitai").name, "civitai")
        self.assertEqual(
            resolve_source("https://civitai.com/articles/42/demo").name,
            "civitai",
        )
        self.assertEqual(
            route_canonical_url("https://www.civitai.com/articles/42/demo?x=1"),
            "https://civitai.com/articles/42",
        )
        with self.assertRaises(ValueError):
            resolve_source("https://unknown.example.com/post")

    def test_safe_content_gate(self) -> None:
        self.assertTrue(civitai.is_safe_item({"nsfw": False, "nsfwLevel": "None"}))
        self.assertTrue(civitai.is_safe_item({"nsfw": False, "nsfwLevel": 1}))
        self.assertFalse(civitai.is_safe_item({"nsfw": True, "nsfwLevel": "None"}))
        self.assertFalse(civitai.is_safe_item({"nsfw": False, "nsfwLevel": "Mature"}))
        self.assertFalse(civitai.is_safe_item({"nsfw": False, "nsfwLevel": 8}))

    def test_extract_generation_meta_preserves_unknowns(self) -> None:
        meta = {
            "prompt": "cinematic wide shot, rainy neon street, 35mm lens",
            "negativePrompt": "blurry, watermark",
            "Model": "Wan2.1_T2V_14B",
            "steps": 28,
            "cfgScale": 6.5,
            "seed": 424242,
            "sampler": "Euler",
            "resources": [{"name": "FilmGrainLoRA", "type": "lora", "weight": 0.7}],
        }
        parsed = civitai.extract_generation_meta(meta)
        self.assertEqual(parsed["prompt"], meta["prompt"])
        self.assertEqual(parsed["negative_prompt"], "blurry, watermark")
        self.assertEqual(parsed["params"]["model"], "Wan2.1_T2V_14B")
        self.assertEqual(parsed["params"]["cfg_scale"], 6.5)
        self.assertEqual(parsed["params"]["resources"][0]["weight"], 0.7)
        self.assertNotIn("clip_skip", parsed["params"])

        empty = civitai.extract_generation_meta(None)
        self.assertEqual(empty, {"prompt": "", "negative_prompt": "", "params": {}})

    def test_fetch_image_metadata_and_merge_media_compat(self) -> None:
        sample_payload = {
            "items": [
                {
                    "id": 778899,
                    "username": "director_x",
                    "createdAt": "2026-12-20T10:00:00Z",
                    "url": "https://image.civitai.com/x/778899.jpeg",
                    "nsfw": False,
                    "nsfwLevel": "None",
                    "meta": {
                        "prompt": "0s-3s: slow dolly in on lantern.\n3s-5s: camera tilts up.",
                        "steps": 25,
                        "cfgScale": 5.5,
                        "seed": 1001,
                    },
                }
            ]
        }
        doc = civitai.fetch_image_metadata(
            778899,
            opener=lambda req, timeout=15.0: _FakeHTTPResponse(sample_payload),
        )
        self.assertEqual(doc["source"], "civitai")
        self.assertEqual(doc["url"], "https://civitai.com/images/778899")
        self.assertEqual(len(doc["blocks"]), 2)
        self.assertEqual(doc["blocks"][1]["k"], "PROMPT")
        self.assertEqual(doc["blocks"][1]["extra"]["params"]["steps"], 25)

        broken = copy.deepcopy(doc)
        broken["blocks"][0]["media"] = []
        broken["blocks"][0]["warning"] = "media_skeleton_detected"
        merged, changed = merge_media(broken, doc)
        self.assertTrue(changed)
        self.assertNotIn("warning", merged["blocks"][0])
        self.assertEqual(merged["blocks"][0]["media"], doc["blocks"][0]["media"])

    def test_fetch_article_dom_and_api_enrichment(self) -> None:
        dom_blocks = [
            {
                "k": "P",
                "t": "Keyframe breakdown with reference image.",
                "media": [],
                "links": ["https://civitai.com/images/556677"],
            },
            {
                "k": "DIV",
                "t": "",
                "media": [],
                "links": [],
                "warning": "media_skeleton_detected",
            },
        ]
        fake_page = _FakePage(
            final_url="https://civitai.com/articles/8888/camera-control-guide",
            title="Camera Control Guide",
            blocks=dom_blocks,
        )
        api_payload = {
            "items": [
                {
                    "id": 556677,
                    "username": "vfx_lab",
                    "url": "https://image.civitai.com/x/556677.png",
                    "nsfw": False,
                    "nsfwLevel": 1,
                    "meta": {"prompt": "anamorphic tracking shot", "steps": 30},
                }
            ]
        }

        doc = civitai.fetch_article(
            fake_page,
            "https://civitai.com/articles/8888/old-slug",
            opener=lambda req, timeout=15.0: _FakeHTTPResponse(api_payload),
        )
        self.assertEqual(doc["title"], "Camera Control Guide")
        self.assertEqual(doc["url"], "https://civitai.com/articles/8888")
        self.assertEqual(len(doc["blocks"]), 3)
        self.assertEqual(doc["blocks"][1]["warning"], "media_skeleton_detected")
        self.assertEqual(doc["blocks"][2]["k"], "PROMPT")
        self.assertEqual(doc["blocks"][2]["extra"]["params"]["steps"], 30)

    def test_fetch_article_rejects_redirect_mismatch(self) -> None:
        fake_page = _FakePage(
            final_url="https://civitai.com/articles/9999/other-post",
            title="Other Post",
            blocks=[{"k": "P", "t": "text", "media": [], "links": []}],
        )
        with self.assertRaises(ValueError):
            civitai.fetch_article(
                fake_page, "https://civitai.com/articles/8888", enrich_api=False
            )

    def test_http_errors_map_to_runtime_error_kinds(self) -> None:
        def raise_403(req: Any, timeout: float = 15.0) -> Any:
            raise urllib.error.HTTPError(
                req.full_url, 403, "Forbidden", {}, io.BytesIO(b"")
            )

        def raise_429(req: Any, timeout: float = 15.0) -> Any:
            raise urllib.error.HTTPError(
                req.full_url, 429, "Too Many Requests", {}, io.BytesIO(b"")
            )

        with self.assertRaises(RuntimeError) as ctx_403:
            civitai.fetch_image_metadata(1, opener=raise_403)
        self.assertEqual(error_kind(ctx_403.exception), "access_blocked")

        with self.assertRaises(RuntimeError) as ctx_429:
            civitai.fetch_image_metadata(1, opener=raise_429)
        self.assertEqual(error_kind(ctx_429.exception), "transient")

    def test_fetch_feed_deduplicates_article_urls(self) -> None:
        fake_page = _FakePage(
            final_url=civitai.SEED_URL,
            title="Articles",
            blocks=[],
            feed_links=[
                {"href": "https://civitai.com/articles/101/slug-a", "title": "Post 101"},
                {
                    "href": "https://civitai.com/articles/101/slug-b?ref=1",
                    "title": "Post 101 dup",
                },
                {"href": "https://civitai.com/models/202", "title": "Ignore model"},
            ],
        )
        items = civitai.fetch_feed(fake_page, pages=1)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["url"], "https://civitai.com/articles/101")


if __name__ == "__main__":
    unittest.main()
