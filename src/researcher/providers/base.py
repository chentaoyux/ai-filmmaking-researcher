"""Research answer provider protocol and shared result types."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Protocol


class ProviderError(RuntimeError):
    """Raised when a provider cannot return a usable, attributable answer."""


@dataclass(frozen=True)
class ProviderAnswer:
    """Answer text plus the sources the provider actually cited.

    ``citations`` only carries URLs the provider returned in its own payload.
    Nothing is inferred or back-filled here, so an empty tuple honestly means
    "the provider returned no sources".
    """

    text: str
    citations: tuple[str, ...] = ()
    provider: str = ""
    model: str = ""
    usage: dict[str, Any] | None = None


class ResearchProvider(Protocol):
    name: str
    domain: str
    default_model: str
    api_key_env: str

    def answer(
        self,
        query: str,
        *,
        model: str | None = None,
        system: str | None = None,
        timeout: float = 90.0,
        opener: Any = None,
    ) -> ProviderAnswer: ...
