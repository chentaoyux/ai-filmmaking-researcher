"""Research provider protocol implementation and name resolution registry."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable

from researcher.providers import perplexity
from researcher.providers.base import ProviderAnswer, ResearchProvider


@dataclass(frozen=True)
class _FunctionProvider:
    name: str
    domain: str
    default_model: str
    api_key_env: str
    _answer: Callable[..., ProviderAnswer]

    def answer(
        self,
        query: str,
        *,
        model: str | None = None,
        system: str | None = perplexity.DEFAULT_SYSTEM,
        timeout: float = 90.0,
        opener: Any = None,
    ) -> ProviderAnswer:
        return self._answer(
            query, model=model, system=system, timeout=timeout, opener=opener
        )


PERPLEXITY_PROVIDER = _FunctionProvider(
    name=perplexity.SOURCE_NAME,
    domain=perplexity.DOMAIN,
    default_model=perplexity.DEFAULT_MODEL,
    api_key_env=perplexity.API_KEY_ENV,
    _answer=perplexity.answer,
)

PROVIDERS: dict[str, ResearchProvider] = {
    "perplexity": PERPLEXITY_PROVIDER,
}

# Host-style spellings users type in practice, mapped to registry keys.
_ALIASES: dict[str, str] = {
    "perplexity.ai": "perplexity",
    "www.perplexity.ai": "perplexity",
    "api.perplexity.ai": "perplexity",
}


def list_providers() -> list[str]:
    return sorted(PROVIDERS.keys())


def resolve_provider(name: str) -> ResearchProvider:
    """Resolve a provider by registry name or host-style spelling."""
    key = name.strip().lower().rstrip("/")
    key = _ALIASES.get(key, key)
    if key in PROVIDERS:
        return PROVIDERS[key]
    raise ValueError(f"Unsupported provider: {name}")
