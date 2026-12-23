from __future__ import annotations

import copy
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from researcher import config
from researcher.ops.audit import run_audit
from researcher.ops.recover import merge_media
from researcher.ops.runtime import retry_transient, writer_run, error_kind
from researcher.skills_manager import install_skills
from researcher.storage.db import archive_article, connect_db
from researcher.storage.parser import extract_timeline, parse_cases
from researcher.sources.higgsfield import SEED_URL


class ReliabilityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_cli_utf8_under_legacy_redirected_encoding(self):
        env = {**os.environ, "PYTHONIOENCODING": "cp1252", "PYTHONUTF8": "0"}
        proc = subprocess.run([sys.executable, "-m", "researcher", "skills", "validate"],
                              env=env, capture_output=True, check=False)
        self.assertEqual(proc.returncode, 0, proc.stderr.decode("utf-8", errors="replace"))
        self.assertIn("完全一致", proc.stdout.decode("utf-8"))

    def test_skill_dry_run_and_backup(self):
        target = self.root / 'skills'
        name = 'kling-4-5-animation-studio'
        install_skills([name], target, dry_run=True)
        self.assertFalse(target.exists())
        installed = install_skills([name], target)[0]
        install_skills([name], target)  # idempotent
        local = installed / 'local_notes.md'
        local.write_text('personal edits')
        with self.assertRaises(FileExistsError):
            install_skills([name], target)
        self.assertEqual(local.read_text(), 'personal edits')
        install_skills([name], target, replace=True)
        self.assertFalse(local.exists())
        backups = list(target.glob('.skill-backups/*/' + name + '/local_notes.md'))
        self.assertEqual(len(backups), 1)
        self.assertEqual(backups[0].read_text(), 'personal edits')

    def test_skill_core_explicit_gate(self):
        with self.assertRaises(ValueError):
            install_skills(['ai-filmmaking-researcher'], self.root / 'skills')

    def test_parser_version_compatible(self):
        prompt = '0s–3s: Opening.\n3s–5s: Ending.'
        self.assertEqual(extract_timeline(prompt, 1), [])
        self.assertEqual([(x['start'], x['end']) for x in extract_timeline(prompt)], [(0, 3), (3, 5)])
        chinese = '第1镜 0–3秒：开场\n第2镜 3–5秒：结束'
        self.assertEqual([x['action'] for x in extract_timeline(chinese)], ['开场', '结束'])

    def test_writer_lock_and_log(self):
        with writer_run('first', self.root) as run:
            with self.assertRaises(RuntimeError):
                with writer_run('second', self.root):
                    pass
            run['exit_code'] = 1
        self.assertFalse((self.root / 'monitor/.writer.lock').exists())
        with self.assertRaises(ValueError):
            with writer_run('exception', self.root):
                raise ValueError('test')
        logs = [json.loads(line) for line in (self.root / 'monitor/runs.jsonl').read_text().splitlines()]
        self.assertEqual([r['status'] for r in logs], ['partial_failure', 'failed'])
        self.assertFalse((self.root / 'monitor/.writer.lock').exists())

    def test_bounded_retries(self):
        with patch('builtins.print'):
            calls = []
            sleeps = []
            def flaky():
                calls.append(1)
                if len(calls) < 3:
                    raise TimeoutError('retry')
                return 'done'
            self.assertEqual(retry_transient(flaky, sleep=sleeps.append), 'done')
            self.assertEqual(sleeps, [1, 2])
            self.assertEqual(error_kind(RuntimeError('HTTP 403')), 'access_blocked')
            calls.clear()
            def forbidden():
                calls.append(1)
                raise RuntimeError('HTTP 403')
            with self.assertRaises(RuntimeError):
                retry_transient(forbidden, sleep=sleeps.append)
            self.assertEqual(len(calls), 1)

    def test_media_requires_same_revision(self):
        old = {'title':'t', 'url':SEED_URL, 'blocks':[{'k':'MEDIA','t':'a','media':[], 'links':[], 'warning':'missing'}]}
        newer = copy.deepcopy(old)
        newer['blocks'][0]['media'] = [{'type':'IMG','url':'https://example.com/a','alt':''}]
        newer['blocks'][0].pop('warning')
        merged, changed = merge_media(old, newer)
        self.assertTrue(changed)
        self.assertEqual(merged, newer)
        self.assertIn('warning', old['blocks'][0])
        newer['blocks'][0]['t'] = 'different'
        with self.assertRaises(ValueError):
            merge_media(old, newer)

    def test_audit_includes_new_articles(self):
        lib = self.root / 'library'
        conn = connect_db(lib)
        sample = config.read_json(config.SEEDS_DIR / 'sample.json')
        sample['url'] = SEED_URL + '-test-a'
        archive_article(conn, sample, lib)
        sample['url'] = SEED_URL + '-test-b'
        archive_article(conn, sample, lib)
        conn.close()
        config.write_atomic(lib / 'monitor/backfill.json', [SEED_URL + '-test-a'])
        with patch.object(config, 'LIBRARY_DIR', lib):
            run_audit()
        report = config.read_json(lib / 'backfill-summary.json')
        self.assertEqual(report['counts']['articles'], 2)
        self.assertEqual(report['counts']['prompts'], 24)

if __name__ == '__main__':
    unittest.main()
