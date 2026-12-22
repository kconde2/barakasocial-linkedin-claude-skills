"""Offline routing contract: fields come from the conversation, never from scanning prose."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1] / 'skills'
NAME = 'linkedin-comment-writer'


class Routing(unittest.TestCase):
    def route(self, direct='', **fields):
        path = ROOT / (NAME + direct) / 'scripts/comments.py'
        self.assertTrue(path.is_file(), path)
        args = [sys.executable, str(path)]
        for key, value in fields.items():
            args.append('--' + key if value is True else f'--{key}={value}')
        return json.loads(subprocess.check_output(args, text=True))

    def test_only_ask_intent_keep_id(self):
        result = self.route(postNumber=42)
        self.assertEqual((result['need'], result['postNumber']), (['intent'], 42))
        self.assertEqual(self.route(postNumber=42, intent='first')['need'], ['post'])
        self.assertEqual(self.route(postNumber=42, intent='first', connected=True)['read'], 'get_post')

    def test_incoming_is_not_first_comment(self):
        result = self.route(postNumber=42, incoming='Et les 50 salariés ?', connected=True)
        self.assertEqual((result['mode'], result['read'], result['postNumber']), ('reply', 'get_post', 42))
        self.assertEqual(self.route('-reply', owner='own', post='En 2025', firstComment='Mon lien')['need'], ['incoming'])
        self.assertEqual(self.route(intent='first', incoming='Pourquoi ?', postNumber=42)['need'], ['intent'])

    def test_external_requires_actual_text_even_with_id(self):
        for direct in ('', '-reply', '-external'):
            res = self.route(direct, owner='external', postNumber=42, connected=True)
            self.assertFalse(res['read'])
            self.assertIn('post', res['need'])
        res = self.route('-external', context_post='En 2025, 42 essais')
        self.assertEqual((res['mode'], res['postNumber'], res['need']), ('external', None, []))
        self.assertEqual(self.route('-reply', owner='external', context_post='Son post', incoming='20 ?')['need'], [])

    def test_direct_and_historical_modes(self):
        for mode in ('first', 'routed', 'second', 'manage', 'reply', 'external'):
            kind = mode if mode in ('reply', 'external') else 'own'
            for direct in ('', '-' + kind):
                res = self.route(direct, intent=mode, postNumber=42, connected=True,
                                 owner='external' if mode == 'external' else 'own',
                                 context_post='Post', incoming='Pourquoi ?' if mode == 'reply' else '')
                self.assertEqual((res['skill'], res['mode'], res['need']), (NAME + '-' + kind, mode, []))
        self.assertEqual(self.route('-own', post='Mon post', intent='first', published=True)['mode'], 'second')
        self.assertEqual(self.route('-own', intent='manage', post='Mon post')['need'], ['connection', 'postNumber'])
        self.assertEqual(self.route('-reply', intent='manage', postNumber=42)['need'], ['intent'])
        self.assertEqual(self.route(intent='first', ambiguous=True)['need'], ['target'])

    def test_reply_never_asks_irrelevant_owner(self):
        self.assertEqual(self.route('-reply', post='Texte', incoming='Pourquoi ?')['need'], [])
        self.assertEqual(self.route('-reply')['need'], ['post', 'incoming'])
        self.assertEqual(self.route(intent='reply', postNumber=42, incoming='Comment ?')['need'], ['post'])

    def test_labeled_request_distinguishes_numbers_and_received_words(self):
        for message in ('post #42, Léa écrit : Et les 30 jours ?',
                        'ID BarakaSocial 42 - commentaire reçu : 2025 aussi ?'):
            res = self.route(message=message, connected=True)
            self.assertEqual((res['mode'], res['postNumber'], res['read']), ('reply', 42, 'get_post'))
        for prose in ('30 jours en 2025', '42 %', 'Post de Léa : 42', 'https://example.org/42'):
            self.assertIsNone(self.route(message=prose)['postNumber'])
        self.assertEqual(self.route(message='post #42', connected=True)['need'], ['intent'])
        self.assertEqual(self.route(message='post #42', postNumber=53)['need'], ['target'])

    def test_account_today_scoped_pagination(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location('comments', ROOT / NAME / 'scripts/comments.py')
        tool = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(tool)
        self.assertTrue(hasattr(tool, 'today_plan'))
        def plan(pages):
            return tool.today_plan('2026-03-08', 'America/New_York', 17, pages)
        row = dict(postNumber=42, publicId='00000000-0000-4000-8000-000000000042',
                   postUrl='https://example.org/900', publishedAt='2026-03-09T03:30:00Z',
                   destinationId=17, status='published', network='linkedin')
        query = plan([])
        self.assertEqual(query, {'read': 'list_posts', 'args': {'network': 'linkedin',
                         'destinationId': 17, 'status': 'published', 'page': 1,
                         'publishedFrom': '2026-03-08', 'publishedTo': '2026-03-08'}})
        first = dict(page=1, lastPage=2, posts=[row, dict(row, postNumber=3, destinationId=18),
                     dict(row, postNumber=4, status='scheduled'), dict(row, postNumber=5, network='facebook'),
                     dict(row, postNumber=6, publishedAt='2026-03-08T03:00:00Z'),
                     dict(row, postNumber=7, publishedAt=None, scheduledAt=row['publishedAt'])])
        self.assertEqual(plan([first])['args']['page'], 2)
        def last(*rows):
            return dict(page=2, lastPage=2, posts=list(rows))
        self.assertEqual(plan([first, last()]), {'read': 'get_post', 'args': {'postNumber': 42, 'destinationId': 17}})
        self.assertEqual(plan([first, last(dict(row, postNumber=9))])['need'], ['target'])
        self.assertEqual(plan([dict(page=1, lastPage=1, posts=[])])['need'], ['target'])
        self.assertEqual(plan([dict(page=1, lastPage=1, posts=[dict(row, postNumber=None, id=1)])])['need'], ['target'])
        schema = {'properties': {'postNumber': {}, 'destinationId': {}}, 'required': ['postNumber', 'destinationId']}
        self.assertEqual(tool.post_args(schema, row), {'postNumber': 42, 'destinationId': 17})
        legacy = {'properties': {'postId': {}}}
        with self.assertRaises(ValueError):
            tool.post_args(legacy, row)
        self.assertEqual(tool.post_args(legacy, dict(row, postId=33)), {'postId': 33})
        for bad in (row['publicId'], row['postUrl'], True, -5, None):
            with self.assertRaises(ValueError):
                tool.post_args(schema, dict(row, postNumber=bad))

    def test_today_is_not_an_external_lookup(self):
        self.assertEqual(self.route('-external', today='2026-03-08', connected=True)['need'], ['post'])
        self.assertEqual(self.route('-own', today='2026-03-08', connected=True, intent='second')['need'], ['destinationId', 'zone'])
        self.assertEqual(self.route('-own', today='2026-03-08', intent='second')['need'], ['post'])

    def test_today_request_cli_keeps_number_and_published_status(self):
        path = ROOT / NAME / 'scripts/comments.py'
        args = [sys.executable, str(path), '--owner', 'own', '--intent', 'first', '--today',
                '2026-03-08', '--zone', 'America/New_York', '--destinationId', '17', '--connected', '--pages']
        page = dict(page=1, lastPage=1, posts=[dict(postNumber=42, network='linkedin',
                    status='published', destinationId=17, publishedAt='2026-03-08T12:00:00Z')])
        result = json.loads(subprocess.check_output(args, input=json.dumps([page]), text=True))
        self.assertEqual((result['mode'], result['read'], result['args']),
                         ('second', 'get_post', {'postNumber': 42, 'destinationId': 17}))
