"""Exercise the local caption renderer and both locked routes."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

try:
    from PIL import Image
except ImportError:
    Image = None

SCRIPTS = Path(__file__).resolve().parents[1] / 'skills/linkedin-image-meme-caption/scripts'


class Caption(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def cli(self, script, *args, ok=True):
        result = subprocess.run([sys.executable, '-B', SCRIPTS / script, *args], cwd=self.root,
                                env=dict(os.environ, BARAKASOCIAL_FLOW_DIR=str(self.root)),
                                capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, ok, result.stderr + result.stdout)
        return result.stderr

    def test_routes_and_fresh_consent(self):
        def flow(*args, **kw):
            self.cli('flow.py', *args, **kw)
        flow('start', 'routed')
        common = 'inputs search inspect rights gallery check'.split()
        for step in common + ['handback']:
            flow('done', step)
        flow('done', 'save', ok=False)
        flow('start', 'direct')
        flow('author', 'oui')
        for step in common + ['show']:
            flow('done', step)
        flow('done', 'choice', '--answer', 'oui', ok=False)
        flow('author', 'image 1')
        flow('done', 'choice', '--answer', 'image 1')
        flow('done', 'verify')
        flow('author', 'oui pour envoyer')
        flow('done', 'save', '--answer', 'oui pour envoyer')
        flow('done', 'attach', '--answer', 'oui pour envoyer', ok=False)
        flow('author', 'oui pour associer')
        flow('done', 'attach', '--answer', 'oui pour associer')
        flow('done', 'readback')
        flow('offer', 'other', 'stop')
        flow('author', 'stop')
        flow('done', 'next', '--choice', 'stop', '--answer', 'stop')


@unittest.skipIf(Image is None, 'Pillow is optional')
class Render(unittest.TestCase):
    cli = Caption.cli

    def setUp(self):
        Caption.setUp(self)
        self.photos = []
        for color in ['red', 'blue']:
            Image.new('RGB', (600, 450), color).save(self.root / (color + '.png'))
            self.photos.append(dict(file=color + '.png', source='fixture', privacy_checked=True,
                                    rights='cleared', evidence='test only'))
        self.one = dict(layout='single', photos=self.photos[:1], setup="L'été à Montréal", payoff='Déjà fini !')
        self.two = dict(layout='rows', photos=self.photos, title='Coût < délai ?',
                        setup='Ce qui était prévu', payoff='Ce qu’on a livré')

    def render(self, items, *flags, ok=True):
        (self.root / 'in.json').write_text(json.dumps(items), encoding='utf-8')
        return self.cli('caption.py', 'in.json', 'out', *flags, ok=ok)

    def test_french_gallery(self):
        self.render([self.one, self.two])
        out = self.root / 'out'
        page = (out / 'gallery.html').read_text(encoding='utf-8')
        self.assertIn('Coût &lt; délai ?', page)
        self.assertIn('Ce qu’on a livré', page)
        with Image.open(out / '1.png') as im:
            self.assertEqual(im.size, (1200, 1200))
            self.assertEqual(im.getpixel((600, 300)), (255, 0, 0))
            heights = []
            for top, bottom in [(720, 920), (920, 1200)]:
                band = im.crop((0, top, 1200, bottom)).convert('L').point(lambda p: 255-p)
                _, y, _, end = band.getbbox()
                heights.append(end-y)
            self.assertGreater(heights[1], heights[0])
        with Image.open(out / '2.png') as im:
            for pt in [(600, 350), (800, 200), (800, 700)]:
                self.assertEqual(im.getpixel(pt), (0, 0, 0))
            self.assertEqual(im.getpixel((300, 450)), (255, 0, 0))
            self.assertEqual(im.getpixel((300, 950)), (0, 0, 255))
            self.assertEqual(im.getpixel((620, 250)), (255, 255, 255))

    def test_overflow(self):
        for key, text in [('payoff', 'É'*100), ('setup', 'déjà '*120), ('title', 'long '*120)]:
            self.assertIn('overflow', self.render([dict(self.two, **{key: text})], ok=False))
            self.assertFalse((self.root / 'out').exists())

    def test_speech_bubble(self):
        speech = dict(layout='speech', title='Réunion terminée ?', photos=self.photos[:1],
                      speech="On en refait une ?", bubble=[80, 260, 570, 220], tail=[750, 590],
                      attribution_checked=True)
        for fields in [dict(speech='incompréhensible'*6), dict(bubble=[0, 0, 120, 45]),
                       dict(tail=[150, 300]), dict(attribution_checked=False)]:
            error = self.render([dict(speech, **fields)], ok=False)
            if 'speech' in fields:
                self.assertIn('overflow', error)
        self.render([speech])
        with Image.open(self.root / 'out/1.png') as im:
            self.assertEqual(im.getpixel((90, 60)), (255, 255, 255))
            self.assertEqual(im.getpixel((80, 360)), (0, 0, 0))
            self.assertEqual(im.getpixel((110, 300)), (255, 255, 255))
            self.assertEqual(im.getpixel((750, 590)), (0, 0, 0))
            self.assertEqual(im.getpixel((900, 590)), (255, 0, 0))
            self.assertEqual(im.crop((110, 290, 620, 450)).convert("L").getextrema()[0], 0)

    def test_permissions(self):
        photo = self.photos[-1]
        for change in [dict(evidence=''), dict(privacy_checked=False), dict(rights='denied')]:
            self.render([dict(self.two, photos=[self.photos[0], dict(photo, **change)])], '--preview', ok=False)
        photo['rights'] = 'unknown'
        self.render([self.two], '--preview')
        self.assertTrue((self.root / 'out/1-private.png').exists())
        self.assertIn('PRIVATE', (self.root / 'out/gallery.html').read_text())

    def test_mixed_rights_are_not_cleared(self):
        for photo, status in zip(self.photos, ('supplied', 'unknown')):
            photo.pop('evidence')
            photo['rights'] = status
        licensed = dict(self.one, photos=[dict(self.photos[0], rights='licensed')])
        self.render([self.two, licensed])
        page = (self.root / 'out/gallery.html').read_text()
        self.assertIn('Unverified', page)
        self.assertIn('User supplied', page)
        self.assertIn('Compatible licence', page)
        self.assertNotIn('Cleared', page)
        self.assertTrue((self.root / 'out/1.png').exists())
