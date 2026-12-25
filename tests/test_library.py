"""Unit tests for storage, parser, URL canonicalization, and skills registry."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from researcher import config
from researcher.skills_manager import install_skills, validate_registry
from researcher.sources.higgsfield import SEED_URL, canonical_url
from researcher.storage.db import archive_article, connect_db, discover_articles
from researcher.storage.parser import extract_timeline


class TestResearcherLibrary(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.lib_dir = Path(self.tmp.name)
        self.conn = connect_db(self.lib_dir)
        self.sample = config.read_json(config.SEEDS_DIR / "sample.json")

    def tearDown(self) -> None:
        self.conn.close()
        self.tmp.cleanup()

    def test_canonical_and_discover(self) -> None:
        normalized = canonical_url(
            SEED_URL.replace("/@", "/zh/%40") + "?utm_id=1#section"
        )
        self.assertEqual(normalized, SEED_URL)
        with self.assertRaises(ValueError):
            canonical_url(SEED_URL.replace(".ai/", ".ai.example/"))

        for urls in ([SEED_URL], [SEED_URL, SEED_URL + "-test"], [SEED_URL + "-test"]):
            discover_articles(
                self.conn,
                {"articles": dict.fromkeys(urls, "Test")},
                library_dir=self.lib_dir,
            )
        new_count = self.conn.execute(
            "SELECT count(*) FROM feed WHERE status='new'"
        ).fetchone()[0]
        self.assertEqual(new_count, 1)

    def test_version_history_and_shrink_guard(self) -> None:
        article = self.sample
        article["url"] = SEED_URL + "-test"
        self.assertEqual(
            archive_article(self.conn, article, library_dir=self.lib_dir), "archived"
        )
        self.assertEqual(
            archive_article(self.conn, article, library_dir=self.lib_dir), "unchanged"
        )

        article["blocks"][0]["t"] += " Changed"
        self.assertEqual(
            archive_article(self.conn, article, library_dir=self.lib_dir), "updated"
        )
        self.assertEqual(
            self.conn.execute("SELECT count(*) FROM versions").fetchone()[0], 2
        )

        article["blocks"] = article["blocks"][:10]
        with self.assertRaises(ValueError):
            archive_article(self.conn, article, library_dir=self.lib_dir)
        latest_cases = self.conn.execute(
            "SELECT count(*) FROM cases JOIN latest ON cases.version = latest.id"
        ).fetchone()[0]
        self.assertEqual(latest_cases, 12)

    def test_timeline_extraction(self) -> None:
        prompt = (
            "0:00-0:04 Low angle tracking shot across wet floor.\n"
            "0:04-0:08 Close-up fisheye reaction, locked camera.\n"
        )
        segments = extract_timeline(prompt)
        self.assertEqual(len(segments), 2)
        self.assertEqual(segments[0]["start"], 0.0)
        self.assertEqual(segments[1]["end"], 8.0)
        self.assertIn("低机位", segments[0]["direction"])
        self.assertIn("跟拍", segments[0]["direction"])
        self.assertIn("特写", segments[1]["direction"])

    def test_skills_registry_and_install(self) -> None:
        errors = validate_registry()
        self.assertEqual(errors, [], f"Registry errors: {errors}")

        target = self.lib_dir / "installed_skills"
        installed = install_skills(install_all=True, target_dir=target)
        self.assertEqual(len(installed), 3)
        self.assertTrue((target / "kling-4-5-animation-studio" / "SKILL.md").is_file())
        self.assertTrue((target / "vidu-q4-fu-architect" / "SKILL.md").is_file())
        for path in ("SKILL.md", "LICENSE", "references/SETUP.md", "scripts/pplx-setup.sh"):
            self.assertTrue((target / "perplexity-research" / path).is_file(), path)
        self.assertFalse((target / "ai-filmmaking-researcher").exists())


if __name__ == "__main__":
    unittest.main()
