"""Skill registry inspection, validation, and installation (core vs distilled)."""

from __future__ import annotations

import hashlib
import os
import re
import shutil
import tempfile
import uuid
from pathlib import Path
from typing import Any

from researcher import config

VALID_ROLES = ("core", "distilled")


def expected_rel_path(role: str, name: str) -> str:
    if role == "core":
        return f".agents/skills/{name}"
    return f"skills/{name}"


def parse_frontmatter(skill_md: Path) -> dict[str, str]:
    text = skill_md.read_text(encoding="utf-8")
    match = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    if not match:
        return {}
    data: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, val = line.split(":", 1)
            data[key.strip()] = val.strip().strip('"').strip("'")
    return data


def discover_disk_skills() -> dict[str, list[dict[str, Any]]]:
    result: dict[str, list[dict[str, Any]]] = {"core": [], "distilled": []}
    for role, base_dir in (
        ("core", config.CORE_SKILLS_DIR),
        ("distilled", config.DISTILLED_SKILLS_DIR),
    ):
        if not base_dir.exists():
            continue
        for entry in sorted(base_dir.iterdir()):
            skill_md = entry / "SKILL.md"
            if entry.is_dir() and skill_md.is_file():
                fm = parse_frontmatter(skill_md)
                result[role].append(
                    {
                        "name": fm.get("name", entry.name),
                        "dir_name": entry.name,
                        "role": role,
                        "path": str(entry.relative_to(config.ROOT)).replace("\\", "/"),
                        "description": fm.get("description", ""),
                    }
                )
    return result


def validate_registry() -> list[str]:
    """Validate skills/registry.json against .agents/skills and skills/ on disk."""
    errors: list[str] = []
    if not config.SKILLS_REGISTRY_PATH.exists():
        return [f"Missing registry file: {config.SKILLS_REGISTRY_PATH}"]

    registry = config.read_json(config.SKILLS_REGISTRY_PATH)
    disk = discover_disk_skills()
    disk_map = {
        (item["role"], item["dir_name"]): item
        for role in VALID_ROLES
        for item in disk[role]
    }
    seen_keys: set[tuple[str, str]] = set()

    for entry in registry.get("skills", []):
        role = entry.get("role")
        name = entry.get("name")
        rel_path = entry.get("path", "")
        if role not in VALID_ROLES:
            errors.append(f"Invalid role '{role}' for skill '{name}'")
            continue
        key = (role, name)
        if key in seen_keys:
            errors.append(f"Duplicate registry entry: {role}/{name}")
        seen_keys.add(key)
        expected = expected_rel_path(role, name)
        if rel_path != expected:
            errors.append(
                f"Skill '{name}' path mismatch: registry has '{rel_path}', expected '{expected}'"
            )
        if key not in disk_map:
            errors.append(f"Registered {role} skill missing on disk: {expected}/SKILL.md")
        elif disk_map[key]["name"] != name:
            errors.append(
                f"Frontmatter name mismatch in {expected}/SKILL.md: '{disk_map[key]['name']}' != '{name}'"
            )
        if role == "distilled":
            if not entry.get("target_models"):
                errors.append(f"Distilled skill '{name}' must declare target_models")
            if not entry.get("provenance"):
                errors.append(f"Distilled skill '{name}' must declare provenance sources")

    for role, name in sorted(disk_map.keys() - seen_keys):
        errors.append(
            f"Unregistered {role} skill on disk: {expected_rel_path(role, name)}"
        )

    return errors


def print_skills_summary() -> None:
    registry = (
        config.read_json(config.SKILLS_REGISTRY_PATH)
        if config.SKILLS_REGISTRY_PATH.exists()
        else {"skills": []}
    )
    by_role: dict[str, list[dict[str, Any]]] = {"core": [], "distilled": []}
    for item in registry.get("skills", []):
        role = item.get("role", "distilled")
        by_role.setdefault(role, []).append(item)

    print("=== 主技能 (.agents/skills/) — 项目级研究与蒸馏引擎（通用 Agent 自动加载） ===")
    for item in by_role["core"]:
        print(f"  - {item['name']} ({item.get('status', 'active')}) -> {item['path']}")
        print(f"    职责: {item.get('purpose', '')}")

    print("\n=== 产出技能 (skills/) — 从 library 沉淀的可分发创作技能 ===")
    for item in by_role["distilled"]:
        models = ", ".join(item.get("target_models", []))
        print(
            f"  - {item['name']} [{models}] ({item.get('status', 'draft')}) -> {item['path']}"
        )
        print(f"    职责: {item.get('purpose', '')}")
        if item.get("provenance"):
            print(f"    来源: {', '.join(item['provenance'])}")


def install_skills(
    names: list[str] | None = None,
    target_dir: Path | None = None,
    install_all: bool = False,
    include_core: bool = False,
    symlink: bool = False,
    dry_run: bool = False,
    replace: bool = False,
) -> list[Path]:
    """Install distilled (and optionally core) skills into a target Agent skills directory."""
    registry = config.read_json(config.SKILLS_REGISTRY_PATH)
    entries = registry.get("skills", [])
    allowed_roles = {"distilled", "core"} if include_core else {"distilled"}

    if install_all:
        selected = [e for e in entries if e.get("role") in allowed_roles]
    else:
        wanted = set(names or [])
        if not wanted:
            raise ValueError("Specify one or more skill names, or pass --all.")
        by_name = {e["name"]: e for e in entries}
        missing = sorted(wanted - by_name.keys())
        if missing:
            raise ValueError(f"Unknown skill(s): {', '.join(missing)}")
        selected = [by_name[n] for n in names or []]

    dest_root = (target_dir or (Path.home() / ".agents" / "skills")).expanduser().resolve()
    errors = validate_registry()
    if errors:
        raise ValueError("Invalid skill registry: " + "; ".join(errors))
    plans = []
    planned_names = set()
    for entry in selected:
        if entry.get("role") not in allowed_roles:
            raise ValueError(f"Core skill requires --include-core: {entry['name']}")
        src = (config.ROOT / entry["path"]).resolve()
        name = entry["name"]
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", name):
            raise ValueError(f"Invalid skill name: {name}")
        if name in planned_names:
            raise ValueError(f"Duplicate destination skill: {name}")
        planned_names.add(name)
        dest = dest_root / name
        if (not dest.is_symlink() and src == dest.resolve()) or src.is_relative_to(dest) or dest.is_relative_to(src):
            raise ValueError(f"Source and target overlap: {dest}")
        exists = dest.exists() or dest.is_symlink()
        same = (dest.is_symlink() and dest.resolve() == src) if symlink else (
            dest.is_dir() and not dest.is_symlink() and _tree_digest(dest) == _tree_digest(src)
        )
        action = "unchanged" if same else "replace" if exists else "install"
        plans.append((src, dest, action))
        print(f"{action}: {name} -> {dest}")
    if dry_run:
        return [dest for _, dest, _ in plans]
    conflicts = [str(dest) for _, dest, action in plans if action == "replace"]
    if conflicts and not replace:
        raise FileExistsError("Different existing skills preserved; use --dry-run then --replace: " + ", ".join(conflicts))
    dest_root.mkdir(parents=True, exist_ok=True)
    # Stage before touching any existing files; rollback every completed move on error.
    staging = Path(tempfile.mkdtemp(prefix=".skill-stage-", dir=dest_root))
    backups = dest_root / ".skill-backups" / uuid.uuid4().hex
    moved = []
    try:
        for src, dest, action in plans:
            if action != "unchanged":
                stage = staging / dest.name
                if symlink:
                    stage.symlink_to(src, target_is_directory=True)
                else:
                    shutil.copytree(src, stage, symlinks=True)
        for src, dest, action in plans:
            if action == "unchanged":
                continue
            backup = None
            if action == "replace":
                backups.mkdir(parents=True, exist_ok=True)
                backup = backups / dest.name
                os.replace(dest, backup)
            elif dest.exists() or dest.is_symlink():
                raise FileExistsError(f"Destination changed after planning: {dest}")
            moved.append((dest, backup, False))
            os.replace(staging / dest.name, dest)
            moved[-1] = (dest, backup, True)
            if backup is not None:
                print(f"backup: {backup}")
    except BaseException:
        for dest, backup, installed in reversed(moved):
            if installed:
                os.replace(dest, staging / dest.name)
            if backup is not None:
                os.replace(backup, dest)
        raise
    finally:
        shutil.rmtree(staging, ignore_errors=True)
    return [dest for _, dest, _ in plans]


def _tree_digest(root: Path) -> str:
    digest = hashlib.sha256()
    for item in sorted(root.rglob("*")):
        relative = item.relative_to(root).as_posix()
        digest.update(relative.encode() + b"\0")
        if item.is_symlink():
            digest.update(b"L" + os.readlink(item).encode())
        elif item.is_file():
            digest.update(b"F" + item.read_bytes())
        elif item.is_dir():
            digest.update(b"D")
        digest.update(b"\0")
    return digest.hexdigest()
