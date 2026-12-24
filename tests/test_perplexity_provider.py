from __future__ import annotations

import io
import json
import os
import unittest
import urllib.error
from contextlib import redirect_stdout
from typing import Any
from unittest import mock

from researcher import cli
from researcher.providers import perplexity
from researcher.providers.base import ProviderError
from researcher.providers.registry import list_providers, resolve_provider


class _FakeResponse:
    def __init__(self, payload: dict[str, Any]):
        self._raw = json.dumps(payload).encode("utf-8")

    def read(self) -> bytes:
        return self._raw

    def __enter__(self) -> _FakeResponse:
        return self

    def __exit__(self, *args: Any) -> None:
        return None


class _Recorder:
    """Offline opener that records the request instead of using the network."""

    def __init__(self, payload: dict[str, Any] | None = None, error: BaseException | None = None):
        self.payload = payload
        self.error = error
        self.requests: list[Any] = []

    def __call__(self, req: Any, timeout: float | None = None) -> _FakeResponse:
        self.requests.append(req)
        if self.error is not None:
            raise self.error
        assert self.payload is not None
        return _FakeResponse(self.payload)


def _success_payload(**overrides: Any) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "model": "perplexity/sonar",
        "output": [
            {
                "type": "search_results",
                "results": [
                    {"title": "A", "url": "https://example.com/a"},
                    {"title": "B", "url": "https://example.com/b"},
                ],
            },
            {
                "type": "message",
                "role": "assistant",
                "status": "completed",
                "content": [
                    {
                        "type": "output_text",
                        "text": "Kling 4.5 支持 45 秒生成。",
                        "annotations": [],
                    }
                ],
            },
        ],
        "usage": {"total_tokens": 42},
    }
    payload.update(overrides)
    return payload


class BuildPayloadTests(unittest.TestCase):
    def test_default_payload_carries_system_and_user_messages(self) -> None:
        payload = perplexity.build_payload("可灵 4.5 的最长时长是多少")

        self.assertEqual(payload["model"], "perplexity/sonar")
        self.assertEqual(payload["input"], "可灵 4.5 的最长时长是多少")
        self.assertEqual(payload["instructions"], perplexity.DEFAULT_SYSTEM)
        self.assertEqual(payload["tools"], [{"type": "web_search"}])

    def test_payload_omits_system_when_disabled(self) -> None:
        payload = perplexity.build_payload("问题", system=None)

        self.assertNotIn("instructions", payload)
        self.assertEqual(payload["input"], "问题")

    def test_blank_query_is_rejected_before_any_request(self) -> None:
        with self.assertRaises(ProviderError):
            perplexity.build_payload("   ")


class ParseResponseTests(unittest.TestCase):
    def test_reads_citations_from_search_results(self) -> None:
        answer = perplexity.parse_response(_success_payload())

        self.assertEqual(answer.text, "Kling 4.5 支持 45 秒生成。")
        self.assertEqual(
            answer.citations, ("https://example.com/a", "https://example.com/b")
        )
        self.assertEqual(answer.model, "perplexity/sonar")
        self.assertEqual(answer.usage, {"total_tokens": 42})

    def test_reads_search_results_and_deduplicates(self) -> None:
        payload = _success_payload(
            output=[
                {
                    "type": "search_results",
                    "results": [
                        {"title": "A", "url": "https://example.com/a"},
                        {"title": "B", "url": "https://example.com/a"},
                        {"title": "C", "url": "not-a-url"},
                    ],
                },
                {
                    "type": "message",
                    "content": [{"type": "output_text", "text": "答"}],
                },
            ]
        )

        answer = perplexity.parse_response(payload)

        self.assertEqual(answer.citations, ("https://example.com/a",))

    def test_joins_segmented_content(self) -> None:
        payload = _success_payload(
            output=[
                {
                    "type": "message",
                    "content": [
                        {"type": "output_text", "text": "第一段"},
                        {"type": "output_text", "text": "第二段"},
                    ],
                }
            ]
        )

        answer = perplexity.parse_response(payload)

        self.assertEqual(answer.text, "第一段第二段")

    def test_empty_answer_is_an_error_not_a_blank_result(self) -> None:
        payload = _success_payload(
            output=[
                {
                    "type": "message",
                    "content": [{"type": "output_text", "text": "   "}],
                }
            ]
        )

        with self.assertRaises(ProviderError):
            perplexity.parse_response(payload)

    def test_missing_output_is_an_error(self) -> None:
        with self.assertRaises(ProviderError):
            perplexity.parse_response({"model": "perplexity/sonar"})


class AnswerCallTests(unittest.TestCase):
    def test_missing_api_key_fails_without_network(self) -> None:
        recorder = _Recorder(_success_payload())

        with mock.patch.dict(os.environ, {"PERPLEXITY_API_KEY": ""}, clear=False):
            with self.assertRaises(ProviderError) as ctx:
                perplexity.answer("问题", opener=recorder)

        self.assertIn("PERPLEXITY_API_KEY", str(ctx.exception))
        self.assertEqual(recorder.requests, [])

    def test_posts_bearer_token_and_returns_answer(self) -> None:
        recorder = _Recorder(_success_payload())

        answer = perplexity.answer("问题", api_key="test-key", opener=recorder)

        self.assertEqual(len(recorder.requests), 1)
        req = recorder.requests[0]
        self.assertEqual(req.get_method(), "POST")
        self.assertEqual(req.full_url, perplexity.API_URL)
        self.assertEqual(
            req.full_url, "https://api.perplexity.ai/v1/agent"
        )
        self.assertEqual(req.get_header("Authorization"), "Bearer test-key")
        body = json.loads(req.data.decode("utf-8"))
        self.assertEqual(body["model"], "perplexity/sonar")
        self.assertEqual(body["input"], "问题")
        self.assertEqual(body["tools"], [{"type": "web_search"}])
        self.assertEqual(answer.citations[0], "https://example.com/a")

    def test_model_override_reaches_request_body(self) -> None:
        recorder = _Recorder(
            _success_payload(
                model="openai/gpt-6.2-sol",
                output=[
                    {
                        "type": "message",
                        "content": [{"type": "output_text", "text": "ok"}],
                    }
                ],
            )
        )

        perplexity.answer(
            "问题", model="openai/gpt-6.2-sol", api_key="k", opener=recorder
        )

        body = json.loads(recorder.requests[0].data.decode("utf-8"))
        self.assertEqual(body["model"], "openai/gpt-6.2-sol")

    def test_http_error_surfaces_status_for_error_classification(self) -> None:
        error = urllib.error.HTTPError(
            perplexity.API_URL, 401, "Unauthorized", hdrs=None, fp=None
        )
        recorder = _Recorder(error=error)

        with self.assertRaises(RuntimeError) as ctx:
            perplexity.answer("问题", api_key="bad", opener=recorder)

        self.assertIn("401", str(ctx.exception))


class RegistryTests(unittest.TestCase):
    def test_perplexity_is_registered(self) -> None:
        self.assertIn("perplexity", list_providers())

    def test_host_style_names_resolve(self) -> None:
        for name in ("perplexity", "perplexity.ai", "API.Perplexity.ai/"):
            self.assertEqual(resolve_provider(name).name, "perplexity")

    def test_unknown_provider_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            resolve_provider("openai")

    def test_provider_exposes_key_contract(self) -> None:
        provider = resolve_provider("perplexity")

        self.assertEqual(provider.domain, "perplexity.ai")
        self.assertEqual(provider.api_key_env, "PERPLEXITY_API_KEY")
        self.assertEqual(provider.default_model, "perplexity/sonar")


class CliTests(unittest.TestCase):
    def test_providers_command_lists_contract_columns(self) -> None:
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            code = cli.main(["providers"])

        self.assertEqual(code, 0)
        self.assertIn("perplexity", buffer.getvalue())
        self.assertIn("perplexity/sonar", buffer.getvalue())
        self.assertIn("PERPLEXITY_API_KEY", buffer.getvalue())

    def test_ask_without_key_reports_error_and_returns_nonzero(self) -> None:
        buffer = io.StringIO()
        with mock.patch.dict(os.environ, {"PERPLEXITY_API_KEY": ""}, clear=False):
            with redirect_stdout(buffer):
                code = cli.main(["ask", "羊年春晚的 AI 视频有哪些"])

        self.assertEqual(code, 1)
        self.assertIn("PERPLEXITY_API_KEY", buffer.getvalue())

    def test_ask_unknown_provider_is_rejected(self) -> None:
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            code = cli.main(["ask", "问题", "--provider", "openai"])

        self.assertEqual(code, 1)
        self.assertIn("Unsupported provider", buffer.getvalue())


if __name__ == "__main__":
    unittest.main()
