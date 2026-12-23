"""Validate provenance pins and preregistered research without altering archives."""
from __future__ import annotations

import hashlib
import json
from collections import Counter
from pathlib import Path

from researcher import config


def validate_research(root: Path | None = None) -> list[str]:
    root = (root or config.ROOT).resolve()
    errors: list[str] = []
    cache: dict[str, tuple[dict, list]] = {}

    def read(path: Path):
        return json.loads(path.read_text(encoding="utf-8"))

    def source(pin: dict):
        archive = pin["archive"]
        path = (root / archive).resolve()
        if not path.is_relative_to(root / "library"):
            raise ValueError(f"Invalid archive path: {archive}")
        if archive not in cache:
            cache[archive] = (read(path / "source.json"), read(path / "cases.json"))
        a, cases = cache[archive]
        digest = hashlib.sha256(json.dumps(a, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
        if pin["digest"] != digest or pin["url"] != a["url"]:
            raise ValueError(f"Source pin mismatch: {archive}")
        return a, cases

    dossier = read(root / "research/p1/cards.json")
    ledger = read(root / "research/p1/model-evidence.json")
    protocols = read(root / "experiments/p1-protocols.json")
    if any(doc.get("schema_version") != 1 for doc in (dossier, ledger, protocols)):
        errors.append("Unsupported P1 schema version")
    card_ids = set()
    urls = set()
    for card in dossier["cards"]:
        cid = card["id"]
        if cid in card_ids or card["source"]["url"] in urls:
            errors.append(f"Duplicate card or source: {cid}")
        card_ids.add(cid)
        urls.add(card["source"]["url"])
        try:
            a, cases = source(card["source"])
            if not card["source"]["blocks"] or any(not 1 <= n <= len(a["blocks"]) for n in card["source"]["blocks"]):
                errors.append(f"Invalid source block: {cid}")
            indices = card["source"]["case_indices"]
            if any(not 1 <= n <= len(cases) for n in indices):
                errors.append(f"Invalid case index: {cid}")
            else:
                actual = [{"case": n, "title": cases[n-1]["title"], "params": {k: v for k,v in cases[n-1]["params"].items() if k in ("videoModel", "imageModel", "duration", "aspectRatio", "resolution", "mode")}} for n in indices]
                if actual != card["parameter_records"]:
                    errors.append(f"Parameter evidence mismatch: {cid}")
            if card["status"] != "hypothesis" or card["rendered"] or card["observed_output"] is not None:
                errors.append(f"P1 baseline falsely marked as tested: {cid}")
            if any(not card.get(k) for k in ("author_report", "proposed_rule", "boundary", "original_test", "acceptance", "transfer_target")):
                errors.append(f"Missing research fields: {cid}")
        except (KeyError, ValueError, OSError, IndexError) as exc:
            errors.append(f"{cid}: {exc}")
    if len(card_ids) != 20:
        errors.append("Expected 20 distinct P1 source cards")
    counts = Counter()
    pinned = set()
    latest_count = 0
    unknown = 0
    actual_params = {}
    for pin in ledger["source_versions"]:
        if pin["url"] in pinned:
            errors.append(f"Duplicate snapshot URL: {pin['url']}")
        pinned.add(pin["url"])
        try:
            _, cases = source(pin)
            for n, x in enumerate(cases, 1):
                latest_count += 1
                p = x["params"]
                kind = "videoModel" if p.get("videoModel") else "imageModel" if p.get("imageModel") else None
                if not kind:
                    unknown += 1
                    continue
                key = (kind, p[kind])
                counts[key] += 1
                actual_params[(pin["archive"], n)] = p
        except (KeyError, ValueError, OSError, IndexError) as exc:
            errors.append(str(exc))
    reported = {(g["kind"], g["raw_label"]): g["case_count"] for g in ledger["models"]}
    if counts != reported or len(reported) != len(ledger["models"]) or latest_count != ledger["cases"] or unknown != ledger["unknown_model_cases"] or len(pinned) != ledger["articles"]:
        errors.append("Model ledger counts mismatch against immutable snapshot")
    for model in ledger["models"]:
        for item in model["samples"]:
            p = actual_params.get((item["archive"], item["case"]))
            if p is None or any(p.get(k) != v for k,v in item["params"].items()) or p.get(model["kind"]) != model["raw_label"]:
                errors.append(f"Model sample mismatch: {model['raw_label']} {item['archive']}")
    if ledger["current_capabilities"]["status"] != "not_verified":
        errors.append("Historical parameters must not be labelled verified current capabilities")

    ids = set()
    for item in protocols["experiments"]:
        eid = item["id"]
        if eid in ids:
            errors.append(f"Duplicate experiment: {eid}")
        ids.add(eid)
        if not item["cards"] or not set(item["cards"]) <= card_ids:
            errors.append(f"Unknown linked card: {eid}")
        if item["status"] != "planned" or item["input_mode"] != "text-only":
            errors.append(f"Unexpected execution status or input mode: {eid}")
        if not item["A_addendum"] or not item["B_addendum"] or item["A_addendum"] == item["B_addendum"] or not item.get("single_variable") or not item["pass_criteria"]:
            errors.append(f"Incomplete A/B protocol: {eid}")
        if item["duration_seconds"] <= 0 or any(not 0 <= t <= item["duration_seconds"] for t in item["observe_seconds"]):
            errors.append(f"Invalid observation times: {eid}")
    if len(ids) != 3 or protocols["common"]["runs_per_arm"] != 3 or protocols["result_template"]["status"] != "not_run":
        errors.append("Invalid baseline experiment plan")
    return errors
