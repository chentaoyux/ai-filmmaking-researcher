"""Centralized path configuration and atomic I/O helpers."""

from __future__ import annotations

import json
import os
import tempfile
from datetime import datetime
from pathlib import Path
from typing import Any

# Project root: <repo>/src/researcher/config.py -> parents[2]
ROOT = Path(__file__).resolve().parents[2]

LIBRARY_DIR = ROOT / "library"
DATA_DIR = ROOT / "data"
SEEDS_DIR = DATA_DIR / "seeds"
RESEARCH_DIR = ROOT / "research"

# Plan A:
# - Project-level core/research engine skills live in `.agents/skills/` (auto-discovered by universal agents)
# - Distilled output/production skills live flat in `skills/<name>/` (1-level standard distribution layout)
CORE_SKILLS_DIR = ROOT / ".agents" / "skills"
DISTILLED_SKILLS_DIR = ROOT / "skills"
SKILLS_REGISTRY_PATH = DISTILLED_SKILLS_DIR / "registry.json"

# Optional sibling directory containing original offline benchmark videos
LEGACY_ARCHIVE_DIR = ROOT.parent / "Higgsfield_Kling-4.5-For-Animation"


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_atomic(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    content = (
        value
        if isinstance(value, str)
        else json.dumps(value, ensure_ascii=False, indent=2)
    )
    fd, name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    tmp = Path(name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as stream:
            stream.write(content)
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)


def now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")
