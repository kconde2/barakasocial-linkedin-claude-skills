"""Exercise the normal text and image path through the shipped CLI."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SKILLS = Path(__file__).resolve().parents[1] / 'skills'
WRITER = 'linkedin-post-writer'
IMAGE = WRITER + '-from-image'


class EditorialDiscovery(unittest.TestCase):
    def test_short_path_still_guards_control_and_consent(self):
        for name in (WRITER, IMAGE):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as state:
                script = SKILLS / name / 'scripts/flow.py'

                def step(*args, denied=False):
                    result = subprocess.run([sys.executable, str(script), *args],
                                            env=dict(os.environ, BARAKASOCIAL_FLOW_DIR=state),
                                            text=True, capture_output=True)
                    self.assertEqual(result.returncode == 0, not denied, result.stderr + result.stdout)

                step('start', 'compose')
                step('author', 'Raconte pourquoi je refuse cette mission')
                step('done', 'draft', denied=True)
                if name == IMAGE:
                    step('done', 'discover', denied=True)
                    step('done', 'read')
                    step('done', 'verify')
                    step('skip', 'credit', '--reason', 'original sans tiers')
                step('done', 'discover', '--note', 'Refus de mission : expliquer le choix')
                step('done', 'draft')
                step('done', 'finish', denied=True)
                step('done', 'check')
                step('done', 'save', '--answer', 'Raconte pourquoi je refuse cette mission', denied=True)
                step('author', 'Plus court')
                step('back', 'draft', '--answer', 'Plus court')
                step('done', 'check', denied=True)
                step('stop', '--reason', 'texte seul')
    def test_portable_contract(self):
        copies = set()
        for name in (WRITER, IMAGE, 'linkedin-angle-finder', 'linkedin-topic-finder'):
            folder = SKILLS / name
            instructions = (folder / 'SKILL.md').read_text()
            self.assertIn('references/discovery.md', instructions)
            copies.add((folder / 'references/discovery.md').read_bytes())
            if name in (WRITER, IMAGE):
                self.assertIn('Default: `compose`', instructions)
                flow = json.loads((folder / 'scripts/flow.json').read_text())
                path = flow['modes']['compose']['steps']
                self.assertEqual(path[path.index('discover'):path.index('check')+1],
                                 ['discover', 'draft', 'check'])
                self.assertEqual(path[path.index('save'):], flow['modes']['full']['steps'][flow['modes']['full']['steps'].index('save'):])
        self.assertEqual(len(copies), 1)
