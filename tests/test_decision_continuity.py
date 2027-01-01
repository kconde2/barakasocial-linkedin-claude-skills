"""Synthetic conversations only. No account, host tools or network."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import runpy


ROOT = Path(__file__).resolve().parents[1] / 'skills'
FINDER = ROOT / 'linkedin-image-finder/scripts/flow.py'
SCOPE = dict(target='test:draft-1', revision='7', file='a' * 64, text='b' * 64,
             status='draft', media='empty', rights='compatible')
PENDING = dict(SCOPE, pending='test-upload')


class Decisions(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.env = dict(os.environ, BARAKASOCIAL_FLOW_DIR=tmp.name)
        self.path = Path(tmp.name) / 'linkedin-image-finder.json'

    def call(self, *args, scope=None, deny=False):
        cmd = [sys.executable, '-B', str(FINDER), *args]
        if scope is not None:
            cmd.extend(['--scope', json.dumps(scope)])
        result = subprocess.run(cmd, capture_output=True, text=True, env=self.env)
        if deny:
            self.assertNotEqual(result.returncode, 0, args)
            self.assertIn('GATE:', result.stderr)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def proposals(self):
        self.call('start', 'routed')
        self.call('done', 'need')
        self.call('done', 'mechanism')
        self.call('author', 'Photo contextuelle')
        self.call('done', 'type', '--answer', 'Photo contextuelle')

    def checked(self):
        for step in ('prompt', 'generate', 'verify'):
            self.call('skip', step, '--reason', 'checked by the specialist')

    def test_short_handoff_not_consent_and_legacy_mcp(self):
        self.proposals()
        self.call('author', 'B3')
        self.call('done', 'proposals')
        self.call('done', 'choice', '--relay', '--answer', 'B3')
        self.checked()
        self.call('done', 'save', '--answer', 'B3', deny=True)
        self.call('author', 'Enregistre et joins B3')
        self.call('done', 'save', '--answer', 'Enregistre et joins B3')
        self.call('done', 'attach', '--answer', 'Enregistre et joins B3', deny=True)
        self.call('author', 'oui')
        self.call('done', 'attach', '--answer', 'oui')
        self.call('done', 'handback')

    def test_exact_gallery_reply_answers_upload_but_not_attachment(self):
        self.proposals()
        self.call('done', 'proposals')
        self.call('preview', 'save', scope=SCOPE)
        reply = 'B3, enregistre et joins cette image au brouillon'
        self.call('author', reply)
        self.call('done', 'choice', '--answer', reply)
        self.checked()
        self.call('done', 'save', '--answer', reply, scope=SCOPE)
        self.call('done', 'attach', '--answer', reply, deny=True)
        self.call('author', 'oui')
        self.call('preview', 'attach', scope=PENDING)
        self.call('done', 'attach', '--answer', 'oui', scope=PENDING, deny=True)
        self.call('author', 'oui')
        self.call('done', 'attach', '--answer', 'oui', scope=PENDING)
        self.assertEqual(json.loads(self.path.read_text())['steps']['attach']['scope'], PENDING)

    def test_changed_items_cannot_use_another_items_approval(self):
        gate = runpy.run_path(str(FINDER))['check_action']
        import time
        for key, value in dict(target='test:other', revision='8', text='c'*64, file='f'*64,
                               status='published', media='present', rights='unknown-warned', pending='other').items():
            with self.subTest(key=key):
                state = {'author': ['oui'], 'steps': {'save': {'status': 'done', 'scope': SCOPE}},
                         'preview': {'scope': PENDING, 'step': 'attach', 'early': False, 'at': time.time()}}
                with self.assertRaises(SystemExit):
                    gate(state, 'attach', 'oui', json.dumps(dict(PENDING, **{key: value})), {})
        with patch('time.time', return_value=state['preview']['at'] + 600):
            with self.assertRaises(SystemExit):
                gate(state, 'attach', 'oui', json.dumps(PENDING), {})

    def direct(self):
        self.proposals()
        self.call('done', 'proposals')
        self.call('author', 'B3')
        self.call('done', 'choice', '--answer', 'B3')
        self.checked()
        scope = dict(SCOPE, target='test:2613:network', postNumber='2613', destinationId='network')
        self.call('preview', 'save', scope=scope)
        reply = 'Enregistre et joins cette image au brouillon 2613.'
        self.call('author', reply)
        args = ('done', 'save', '--answer', reply, '--approved-add', '--tools')
        self.call(*args, 'prepare_post_image', scope=scope, deny=True)
        output = self.call(*args, 'attach_approved_images', scope=scope)
        self.assertEqual(json.loads(output.splitlines()[0]), {
            'items': [{'postNumber': 2613, 'expectedRevision': '7', 'destinationId': 'network',
                       'mode': 'add', 'sha256': scope['file']}], 'userRequest': reply})
        self.call(*args, 'attach_approved_images', scope=scope, deny=True)
        return scope

    def test_direct_needs_matching_readback_not_a_second_yes(self):
        scope = self.direct()
        receipt = dict(status='attached', target=scope['target'], sha256=scope['file'],
                       mediaId='42', revision='8', postStatus='draft')
        for change in (dict(status='ready_to_upload'), dict(status='needs_decision'),
                       dict(status='refused'), dict(target='other'), dict(sha256='f'*64),
                       dict(postStatus='published'), dict(replacedMediaId='42')):
            self.call('done', 'attach', '--receipt', json.dumps(dict(receipt, **change)), deny=True)
        self.call('done', 'attach', '--receipt', json.dumps(receipt))
        self.call('done', 'handback')
        state = json.loads(self.path.read_text())
        self.assertNotIn('answer', state['steps']['attach'])
        self.assertEqual(state['steps']['attach']['readback'], receipt)

    def test_conflict_requires_preview_and_new_consent(self):
        scope = self.direct()
        self.call('author', 'oui')
        pending = dict(scope, pending='conflict')
        self.call('preview', 'attach', scope=pending)
        self.call('done', 'attach', '--answer', 'oui', scope=pending, deny=True)
        self.call('author', 'Oui, confirme cette image')
        self.call('done', 'attach', '--answer', 'Oui, confirme cette image', scope=pending)

    def test_direct_refuses_ambiguous_or_out_of_scope_requests(self):
        prepare = runpy.run_path(str(FINDER))['approved_add']
        tools = ['attach_approved_images']
        scope = dict(SCOPE, postNumber='2613')
        for words in ('B3', 'oui', 'go', 'je refuse de joindre cette image', 'dépose cette image',
                      'Ajoute et publie', 'Ajoute si possible', 'Remplace la photo', 'Add and delete',
                      'Ajoute ' + 'x'*500):
            with self.subTest(words=words), self.assertRaises(SystemExit):
                prepare(scope, words, tools)
        with self.assertRaises(SystemExit):
            prepare(dict(scope, rights='unknown-warned'), 'Ajoute cette image', tools)
        self.assertEqual(prepare(scope, 'Joins cette image au post 2613.', tools)['items'][0]['mode'], 'add')

    def test_partial_batch_keeps_only_verified_items(self):
        verify = runpy.run_path(str(FINDER))['verified_add']
        receipts = []
        for number, status in enumerate(('attached', 'needs_decision', 'already_attached'), 1):
            target = f'test:{number}'
            state = {'steps': {'save': {'scope': dict(SCOPE, target=target), 'direct': True}}}
            receipt = dict(target=target, sha256=SCOPE['file'], revision='8', postStatus='draft',
                           mediaId=str(number), status=status)
            if status == 'needs_decision':
                with self.assertRaises(SystemExit):
                    verify(state, json.dumps(receipt))
            else:
                receipts.append(verify(state, json.dumps(receipt))['target'])
        self.assertEqual(receipts, ['test:1', 'test:3'])

    def test_cancel_after_preview_and_new_conversation(self):
        self.proposals()
        self.call('done', 'proposals')
        self.call('author', 'B3')
        self.call('done', 'choice', '--answer', 'B3')
        self.checked()
        self.call('preview', 'save', scope=SCOPE)
        self.call('author', 'oui')
        self.call('author', 'annule')
        for reply in ('oui', 'annule'):
            self.call('done', 'save', '--answer', reply, scope=SCOPE, deny=True)
        self.call('stop', '--reason', 'annule')
        self.call('start', 'routed')
        state = json.loads(self.path.read_text())
        self.assertFalse(state['author'])
        self.assertNotIn('preview', state)
