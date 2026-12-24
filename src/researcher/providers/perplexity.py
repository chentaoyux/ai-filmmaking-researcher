"""Perplexity answer provider (Agent API, ``POST /v1/agent``).

Implementation notes, and the references they follow:

- The Agent API follows the OpenAI Responses shape: the prompt goes in ``input``,
  the system prompt in ``instructions``, and the answer comes back in an
  ``output`` array. See
  https://docs.perplexity.ai/docs/agent-api/quickstart
- Sonar Chat Completions (``/chat/completions``) is legacy and the Agent API
  rejects bare Sonar model ids with HTTP 400, so the model is ``perplexity/sonar``
  and must carry the ``web_search`` tool. See
  https://docs.perplexity.ai/docs/agent-api/migrate-from-sonar
- Web search is opt-in: a request without ``tools`` or ``effort`` answers from
  the model's own knowledge and returns no sources, which would silently drop
  the evidence this project depends on.
- Citations are taken only from the response payload (``search_results`` output
  items and message annotations), never reconstructed locally.
- The official Python library https://github.com/perplexityai/perplexity-py
  reads ``PERPLEXITY_API_KEY`` from the environment and targets
  ``https://api.perplexity.ai``; this module keeps the same env convention.

Only stdlib HTTP is used, matching ``sources/civitai.py``: no new runtime
dependency, and tests inject their own opener instead of touching the network.
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from typing import Any, Callable

from researcher.providers.base import ProviderAnswer, ProviderError

SOURCE_NAME = "perplexity"
DOMAIN = "perplexity.ai"
API_URL = "https://api.perplexity.ai/v1/agent"
DEFAULT_MODEL = "perplexity/sonar"
API_KEY_ENV = "PERPLEXITY_API_KEY"
USER_AGENT = (
    "ai-filmmaking-researcher/2.1 "
    "(+https://github.com/chentaoyux/ai-filmmaking-researcher)"
)

DEFAULT_SYSTEM = (
    "你是 AI 影像领域的研究助理。只依据可核查的公开来源作答，"
    "关键结论后附来源；无法确认的内容直接说明未知，不要推测产品参数。"
)

# Web search is opt-in on the Agent API; without this tool the response carries
# no sources at all.
WEB_SEARCH_TOOL: dict[str, str] = {"type": "web_search"}


def build_payload(
    query: str,
    *,
    model: str = DEFAULT_MODEL,
    system: str | None = DEFAULT_SYSTEM,
) -> dict[str, Any]:
    """Build an Agent API request body."""
    text = query.strip()
    if not text:
        raise ProviderError("查询内容为空，没有可提交的问题。")

    payload: dict[str, Any] = {
        "model": model,
        "input": text,
        "tools": [dict(WEB_SEARCH_TOOL)],
    }
    if system:
        # ``instructions`` is the agent's system prompt; it applies on every turn
        # of the loop. See https://docs.perplexity.ai/docs/agent-api/prompt-guide
        payload["instructions"] = system
    return payload


def _collect_citations(payload: dict[str, Any]) -> tuple[str, ...]:
    """Read citation URLs from the response, preserving provider order."""
    found: list[str] = []
    output = payload.get("output")
    if not isinstance(output, list):
        return ()

    for item in output:
        if not isinstance(item, dict):
            continue

        # Sources arrive as a typed ``search_results`` output item.
        if item.get("type") == "search_results":
            results = item.get("results")
            if isinstance(results, list):
                for result in results:
                    if isinstance(result, dict) and isinstance(result.get("url"), str):
                        found.append(result["url"])

        # Inline citations may also hang off message annotations.
        if item.get("type") == "message":
            content = item.get("content")
            segments = content if isinstance(content, list) else []
            for segment in segments:
                if not isinstance(segment, dict):
                    continue
                annotations = segment.get("annotations")
                if not isinstance(annotations, list):
                    continue
                for annotation in annotations:
                    if isinstance(annotation, dict) and isinstance(
                        annotation.get("url"), str
                    ):
                        found.append(annotation["url"])

    unique: list[str] = []
    for url in found:
        clean = url.strip()
        if clean.startswith(("http://", "https://")) and clean not in unique:
            unique.append(clean)
    return tuple(unique)


def _extract_text(payload: dict[str, Any]) -> str:
    output = payload.get("output")
    if not isinstance(output, list) or not output:
        raise ProviderError("响应缺少 output 数组，无法确认模型是否作答。")

    parts: list[str] = []
    seen_message = False
    for item in output:
        if not isinstance(item, dict) or item.get("type") != "message":
            continue
        seen_message = True
        content = item.get("content")
        if isinstance(content, str):
            parts.append(content)
        elif isinstance(content, list):
            # Message content is a list of segments, usually ``output_text``.
            for segment in content:
                if isinstance(segment, dict) and isinstance(segment.get("text"), str):
                    parts.append(segment["text"])

    if not seen_message:
        raise ProviderError("响应缺少 message 输出，无法确认模型是否作答。")

    text = "".join(parts).strip()
    if not text:
        raise ProviderError("模型返回了空回答，按未完成处理。")
    return text


def parse_response(payload: dict[str, Any], *, model: str = "") -> ProviderAnswer:
    """Turn an Agent API response into a ProviderAnswer."""
    if not isinstance(payload, dict):
        raise ProviderError("响应不是 JSON 对象。")
    usage = payload.get("usage")
    return ProviderAnswer(
        text=_extract_text(payload),
        citations=_collect_citations(payload),
        provider=SOURCE_NAME,
        model=str(payload.get("model") or model or DEFAULT_MODEL),
        usage=usage if isinstance(usage, dict) else None,
    )


def _http_post_json(
    url: str,
    payload: dict[str, Any],
    *,
    api_key: str,
    timeout: float = 90.0,
    opener: Callable[..., Any] | None = None,
) -> dict[str, Any]:
    """POST JSON via stdlib urllib, preserving status codes for error_kind()."""
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": USER_AGENT,
        },
    )
    open_fn = opener or urllib.request.urlopen
    try:
        with open_fn(req, timeout=timeout) as resp:
            raw = resp.read()
            text = (
                raw.decode("utf-8")
                if isinstance(raw, (bytes, bytearray))
                else str(raw)
            )
            return json.loads(text)
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"HTTP {exc.code} from {url}: {exc.reason}") from exc
    except urllib.error.URLError as exc:
        if isinstance(exc.reason, TimeoutError):
            raise TimeoutError(f"Timed out calling {url}") from exc
        raise ConnectionError(f"Network error calling {url}: {exc.reason}") from exc
    except json.JSONDecodeError as exc:
        raise ProviderError(f"响应不是合法 JSON：{url}") from exc


def answer(
    query: str,
    *,
    model: str | None = None,
    system: str | None = DEFAULT_SYSTEM,
    api_key: str | None = None,
    timeout: float = 90.0,
    opener: Callable[..., Any] | None = None,
) -> ProviderAnswer:
    """Ask Perplexity a research question and return text plus cited sources."""
    key = (api_key if api_key is not None else os.environ.get(API_KEY_ENV) or "").strip()
    if not key:
        raise ProviderError(
            f"缺少 {API_KEY_ENV}，未发起请求。请在环境中配置该变量后重试。"
        )

    chosen_model = (model or DEFAULT_MODEL).strip() or DEFAULT_MODEL
    payload = build_payload(query, model=chosen_model, system=system)
    response = _http_post_json(
        API_URL, payload, api_key=key, timeout=timeout, opener=opener
    )
    return parse_response(response, model=chosen_model)
