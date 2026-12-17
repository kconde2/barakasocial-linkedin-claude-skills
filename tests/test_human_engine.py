"""Exercise the local reaction gallery through its public CLI."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

try:
    from PIL import Image
except ImportError:
    Image = None

SCRIPT = Path(__file__).resolve().parents[1] / "skills/linkedin-image-meme-human/scripts/human.py"


@unittest.skipIf(Image is None, "Pillow is optional")
class HumanEngine(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.manifest = self.base / "manifest.json"
        self.out = self.base / "gallery"
        self.history = self.base / "private/history.json"
        self.item = dict(id="abc", file="pair.png", source="https://example.org/a",
                         emotion=["joy", "shock"], layout="vertical", same_person=True,
                         rights="cleared", evidence="Signed <release>")
        self.data = dict(emotion=["joy", "shock"], captions=["C’est\nlivré !", "La facture aussi."],
                         accent="facture", items=[self.item])
        pair = Image.new("RGB", (100, 200), "blue")
        pair.paste("yellow", (0, 100, 100, 200))
        pair.save(self.base / "pair.png")
        pair.rotate(90, expand=True).save(self.base / "wide.png")

    def cli(self, *args, success=True):
        proc = subprocess.run([sys.executable, str(SCRIPT), *args], cwd=self.base.parent,
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode == 0, success, proc.stderr)
        self.assertNotIn("Traceback", proc.stderr)

    def gallery(self, *args):
        self.manifest.write_text(json.dumps(self.data), encoding="utf-8")
        self.cli("gallery", self.manifest, self.out, *args)
        self.html = (self.out / "index.html").read_text(encoding="utf-8")
        return json.loads((self.out / "report.json").read_text(encoding="utf-8"))["items"]

    def test_square_inline_and_reproducible(self):
        row, = self.gallery()
        self.assertIn("data:image/jpeg;base64,", self.html)
        self.assertIn(self.item["source"], self.html)
        self.assertIn("Signed &lt;release&gt;", self.html)
        path = self.out / row["file"]
        original = path.read_bytes()
        with Image.open(path) as image:
            self.assertEqual(image.format, "JPEG")
            self.assertEqual(image.size, (1200, 1200))
            self.assertLess(max(image.getpixel((300, 600))), 20)
            self.assertGreater(image.getpixel((900, 300))[2], 240)
            self.assertLess(image.getpixel((900, 900))[2], 20)
            from PIL import ImageChops
            red, green, _ = image.crop((0, 610, 600, 1200)).split()
            self.assertTrue(any(ImageChops.subtract(red, green).histogram()[101:]))
            self.assertGreater(image.crop((595, 610, 615, 1200)).convert("L").getextrema()[0], 240)
        self.assertEqual(self.gallery(), [row])
        self.assertEqual(path.read_bytes(), original)


    def test_french_punctuation_keeps_its_word(self):
        import runpy
        from PIL import Image, ImageDraw
        draw = ImageDraw.Draw(Image.new('RGB', (620,600)))
        placed = []
        original = draw.text
        def log(pos, word, **kw):
            placed.append((pos[1],word))
            original(pos,word,**kw)
        setattr(draw, 'text', log)
        runpy.run_path(str(SCRIPT))['caption'](draw, 'Le client quand j’ajoute :\n“La facture aussi.”', 0, 'facture')
        self.assertNotIn(':', [word for y,word in placed if y not in [t for t,w in placed if w != ':']])

    def test_rights_and_private_preview(self):
        self.item.update(rights="unknown", evidence="")
        row, = self.gallery("--preview")
        self.assertEqual(row["rights"], "unknown")
        self.assertIn("private preview", self.html.lower())
        self.cli("record", self.out / "report.json", "abc", "--history", self.history,
                 "--post", "post-1", success=False)
        self.assertFalse(self.history.exists())
        self.item.update(rights="denied", evidence="Rejected")
        self.assertEqual(self.gallery("--preview"), [])
        self.item.update(rights="cleared", evidence="  ")
        self.assertEqual(self.gallery(), [])
        self.item.update(evidence="Approved", same_person=False)
        self.assertEqual(self.gallery(), [])

    def test_normal_use_without_proof_and_verified_history(self):
        self.item.pop("evidence")
        for status in ("supplied", "licensed", "unknown"):
            self.item["rights"] = status
            rows = self.gallery()
            self.assertEqual([r["rights"] for r in rows], [status])
            self.assertNotIn("Autorisation documentée", self.html)
            self.assertEqual("non vérifiés" in self.html, status == "unknown")
        self.assertFalse(self.history.exists())
        args = ("record", self.out / "report.json", "abc", "--history", self.history, "--post", "draft-test")
        path = self.out / rows[0]["file"]
        data = path.read_bytes()
        path.write_bytes(data + b"changed")
        self.cli(*args, success=False)
        path.write_bytes(data)
        self.cli(*args)
        self.assertEqual(json.loads(self.history.read_text())[0]["post"], "draft-test")

    def test_horizontal_and_explicit_reversed_boxes(self):
        self.item.update(layout="horizontal", file=str(self.base / "wide.png"))
        row, = self.gallery()
        with Image.open(self.out / row["file"]) as image:
            self.assertGreater(image.getpixel((900, 300))[2], 240)
        self.item.update(boxes=[[100, 0, 200, 100], [0, 0, 100, 100]])
        row, = self.gallery()
        with Image.open(self.out / row["file"]) as image:
            self.assertLess(image.getpixel((900, 300))[2], 20)
            self.assertGreater(image.getpixel((900, 900))[2], 240)

    def test_sort_before_limit_deduplicate_and_record(self):
        Image.new("RGB", (100, 200), "green").save(self.base / "other.png")
        other = dict(self.item, id="other", file="other.png", emotion=["shock", "joy"])
        copy = dict(self.item, id="copy", source="https://example.org/copy")
        self.data["items"] = [other, self.item, copy]
        row, = self.gallery("--history", self.history, "--limit", "1")
        self.assertEqual(row["id"], "abc")
        self.assertFalse(self.history.exists())
        self.assertEqual(self.gallery(), [row])
        self.cli("record", self.out / "report.json", "abc", "--history", self.history,
                 "--post", "post-1")
        self.assertIn("post-1", self.history.read_text(encoding="utf-8"))
        self.data["items"] = [other, copy]
        self.assertEqual(self.gallery("--history", self.history), [])


if __name__ == "__main__":
    unittest.main()
