"""Perplexity answer provider (OpenAI-compatible chat completions).

Implementation notes, and the open-source references they follow:

- Perplexity's Sonar chat completions endpoint is OpenAI-compatible, so the
  request body mirrors the Chat Completions shape documented at
  https://docs.perplexity.ai/docs/legacy/sonar/openai-compatibility
- The official Python library https://github.com/perplexityai/perplexity-py
  reads ``PERPLEXITY_API_KEY`` from the environment when no key is passed and
  targets ``https://api.perplexity.ai``; this module keeps the same env
  convention and base host.
- Citations are taken only from the response payload (``citations`` or
  ``search_results``), never reconstructed locally. See
  https://docs.perplexity.ai/docs/legacy/sonar/quickstart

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
API_URL = "https://api.perplexity.ai/chat/completions"
DEFAULT_MODEL = "sonar"
API_KEY_ENV = "PERPLEXITY_API_KEY"
USER_AGENT = (
    "ai-filmmaking-researcher/2.1 "
    "(+https://github.com/chentaoyux/ai-filmmaking-researcher)"
)

DEFAULT_SYSTEM = (
    "你是 AI 影像领域的研究助理。只依据可核查的公开来源作答，"
    "关键结论后附来源；无法确认的内容直接说明未知，不要推测产品参数。"
)


def build_payload(
    query: str,
    *,
    model: str = DEFAULT_MODEL,
    system: str | None = DEFAULT_SYSTEM,
) -> dict[str, Any]:
    """Build an OpenAI-compatible chat completions payload."""
    text = query.strip()
    if not text:
        raise ProviderError("查询内容为空，没有可提交的问题。")

    messages: list[dict[str, str]] = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": text})
    return {"model": model, "messages": messages}


def _collect_citations(payload: dict[str, Any]) -> tuple[str, ...]:
    """Read citation URLs from the response, preserving provider order."""
    found: list[str] = []

    raw_citations = payload.get("citations")
    if isinstance(raw_citations, list):
        for item in raw_citations:
            if isinstance(item, str):
                found.append(item)
            elif isinstance(item, dict):
                url = item.get("url")
                if isinstance(url, str):
                    found.append(url)

    search_results = payload.get("search_results")
    if isinstance(search_results, list):
        for item in search_results:
            if isinstance(item, dict) and isinstance(item.get("url"), str):
                found.append(item["url"])

    unique: list[str] = []
    for url in found:
        clean = url.strip()
        if clean.startswith(("http://", "https://")) and clean not in unique:
            unique.append(clean)
    return tuple(unique)


def _extract_text(payload: dict[str, Any]) -> str:
    choices = payload.get("choices")
    if not isinstance(choices, list) or not choices:
        raise ProviderError("响应缺少 choices，无法确认模型是否作答。")
    message = choices[0].get("message") if isinstance(choices[0], dict) else None
    if not isinstance(message, dict):
        raise ProviderError("响应缺少 message 字段。")

    content = message.get("content")
    if isinstance(content, str):
        text = content.strip()
    elif isinstance(content, list):
        # Some OpenAI-compatible servers return content segments.
        parts = [
            str(part.get("text", ""))
            for part in content
            if isinstance(part, dict)
        ]
        text = "".join(parts).strip()
    else:
        text = ""

    if not text:
        raise ProviderError("模型返回了空回答，按未完成处理。")
    return text


def parse_response(payload: dict[str, Any], *, model: str = "") -> ProviderAnswer:
    """Turn a chat completions payload into a ProviderAnswer."""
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
