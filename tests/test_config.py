import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


class ConfigTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.repo = self.home / 'repo'
        shutil.copytree(Path(__file__).resolve().parents[1], self.repo,
                        ignore=shutil.ignore_patterns('.git', '.worktrees'))

    def invoke(self, command, backend='/usr/bin/true'):
        return subprocess.run([self.repo / 'scripts' / command, '--apply'],
                              env=dict(os.environ, HOME=str(self.home), SKILL_BACKEND=backend),
                              capture_output=True).returncode

    def test_rules(self):
        self.assertEqual(self.invoke('install'), 0)
        rules = self.home / '.claude/CLAUDE.md'
        block = '<!-- devbar:example -->'
        rules.write_text(rules.read_text() + block)
        self.assertEqual(self.invoke('install'), 0)
        self.assertTrue(rules.read_text().endswith(block))
        rules.write_text('personal edits')
        self.assertNotEqual(self.invoke('install'), 0)
        self.assertEqual(rules.read_text(), 'personal edits')

    def test_rollback(self):
        source = self.repo / 'skills/demo'
        source.mkdir(parents=True)
        (source / 'SKILL.md').write_text('demo')
        (self.repo / 'sources.json').write_text(json.dumps({'tools': {}, 'skills': {
            'demo': {'type': 'local', 'path': 'skills/demo'}}}))
        dest = self.home / '.agents/skills/demo'
        self.assertNotEqual(self.invoke('sync-skills', '/usr/bin/false'), 0)
        self.assertFalse(dest.is_symlink())
        self.assertEqual(self.invoke('sync-skills'), 0)
        self.assertEqual(dest.resolve(), source.resolve())
