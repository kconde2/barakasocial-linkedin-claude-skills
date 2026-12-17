import json
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import image_skill_updates as updates
from package_skill import package_skill
import skill_updates as legacy
from workflow_lock import archive_names

# Release-proof: any preview from 33 on (a later release bumps these skills).
VERSION=r'0\.1\.0-preview\.(3[3-9]|[4-9][0-9])'
VERSIONS=('linkedin-image-finder','linkedin-image-meme','linkedin-image-infographic')
FILES={
    'linkedin-image-finder':{'SKILL.md','references/updates.md','references/styles.md','references/playbook.md','references/panels.md','references/process.md','scripts/skill_updates.py'},
    'linkedin-image-meme':{'SKILL.md','references/panels.md','references/process.md'},
    'linkedin-image-infographic':{'SKILL.md','references/variants.md','references/playbook.md','references/panels.md','references/process.md'},
}
# Skills shipping the visual update helper. Image Meme and Image Infographic ship the more-updates.json
# helper instead (published preview.15/16 helpers reject their names in image-updates.json).
WITH_HELPER=('linkedin-image-finder',)
PUBLISHED_ALLOWLIST=('linkedin-image-finder','linkedin-meme-finder')

class ImageSkillsTest(unittest.TestCase):
    def test_archives_and_update_identity(self):
        for name in VERSIONS:
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                source=ROOT/'skills'/name
                identity=updates.read_identity(source)
                self.assertEqual(identity[0],name)
                self.assertRegex(identity[1],VERSION)
                if name in WITH_HELPER:
                    self.assertEqual((source/'scripts/skill_updates.py').read_bytes(),(ROOT/'scripts/image_skill_updates.py').read_bytes())
                a=package_skill(name,Path(tmp)/'a.zip')
                b=package_skill(name,Path(tmp)/'b.zip')
                self.assertEqual(a.read_bytes(),b.read_bytes())
                with zipfile.ZipFile(a) as z:
                    self.assertEqual(z.namelist(),archive_names(name,FILES[name]))
    def test_cache_and_catalog_are_isolated_from_legacy(self):
        source=(ROOT/'scripts/image_skill_updates.py').read_text()
        self.assertIn('.cache/barakasocial/image-skill-updates', source)
        self.assertNotEqual(updates.CATALOG_URL,legacy.CATALOG_URL)

    def test_legacy_catalog_still_loads(self):
        legacy.validate_catalog(json.loads((ROOT/'updates.json').read_text()))
    def test_visual_catalog_entries_validate_and_unpack(self):
        for name in WITH_HELPER:
            version=updates.read_identity(ROOT/'skills'/name)[1]
            with tempfile.TemporaryDirectory() as tmp:
                archive=package_skill(name,Path(tmp)/'a.zip').read_bytes()
                with zipfile.ZipFile(__import__('io').BytesIO(archive)) as z:
                    files={str(Path(p).relative_to(name)):updates.digest(z.read(p)) for p in z.namelist()}
                release={'url':f'{updates.REPOSITORY}/releases/download/v{version}/{name}.zip','sha256':updates.digest(archive),'files':files,'notes':'Visual skill'}
                updates.validate_catalog({'schema_version':1,'skills':{name:{'latest':version,'releases':{version:release}}}})
                updates.unpack(archive,name,version,release,Path(tmp)/'stage')

    def test_public_catalogue_only_lists_names_published_clients_accept(self):
        # Published preview.15 and preview.16 helpers reject unknown names in image-updates.json.
        catalogue=json.loads((ROOT/'image-updates.json').read_text())
        self.assertLessEqual(set(catalogue['skills']),set(PUBLISHED_ALLOWLIST))
        updates.validate_catalog(catalogue)
        for name in ('linkedin-image-meme','linkedin-image-infographic'):
            self.assertNotIn(name,(ROOT/'image-updates.json').read_text())
            self.assertNotIn(name,(ROOT/'updates.json').read_text())

    def test_meme_finder_history_is_preserved_and_new_names_are_allowed(self):
        catalogue=json.loads((ROOT/'image-updates.json').read_text())
        self.assertEqual(set(catalogue['skills']['linkedin-meme-finder']['releases']),{'0.1.0-preview.15','0.1.0-preview.16'})
        self.assertEqual(updates.SKILLS[:2],PUBLISHED_ALLOWLIST)
        self.assertIn('linkedin-image-meme',updates.SKILLS)
        self.assertIn('linkedin-image-infographic',updates.SKILLS)
        self.assertFalse((ROOT/'skills/linkedin-meme-finder').exists())

    def test_image_finder_routes_by_type_to_renamed_specialists(self):
        text=(ROOT/'skills/linkedin-image-finder/SKILL.md').read_text()
        for needle in ('../linkedin-image-photo/SKILL.md','../linkedin-image-meme/SKILL.md','../linkedin-image-infographic/SKILL.md','Generated image','No image','proven only'):
            self.assertIn(needle,text)
        styles=(ROOT/'skills/linkedin-image-finder/references/styles.md').read_text()
        self.assertIn('route to linkedin-image-meme',styles)
        self.assertIn('route to linkedin-image-infographic',styles)

    def test_old_name_only_survives_in_migration_notes_and_history(self):
        allowed={'image-updates.json','scripts/image_skill_updates.py','skills/linkedin-image-finder/scripts/skill_updates.py','scripts/build_image_update_catalog.py','tests/test_image_skills.py'}
        for path in [*ROOT.glob('skills/**/*.md'),ROOT/'README.md',ROOT/'README.fr.md']:
            rel=path.relative_to(ROOT).as_posix()
            text=path.read_text()
            if 'linkedin-meme-finder' in text and rel not in allowed:
                # Allowed only next to a migration note.
                self.assertTrue('Image Meme' in text or 'linkedin-image-meme' in text, rel)
                self.assertNotIn('../linkedin-meme-finder/',text,rel)

class PhotoRoutingTest(unittest.TestCase):
    def test_photo_is_a_type_and_caption_is_a_meme_source(self):
        import json
        for router, gate, route in (("finder", "type", "proposals"), ("meme", "sources", "search")):
            folder = ROOT / "skills" / f"linkedin-image-{router}"
            steps = json.loads((folder / "scripts/flow.json").read_text())["steps"]
            text = (folder / "SKILL.md").read_text()
            self.assertIn("Montage légendé", steps[gate]["do"])
            self.assertIn("choix multiple", steps[gate]["do"])
            self.assertIn("../linkedin-image-meme-caption/SKILL.md", text)
            self.assertIn("routed", steps[route]["do"])
            for gate_id in ("save", "attach"):
                self.assertTrue(steps[gate_id]["consent"])
                self.assertIn("Montage légendé", steps[gate_id]["do"])
                self.assertIn("aperçu privé", steps[gate_id]["do"])
                if router == "finder":
                    self.assertIn("Photo contextuelle", steps[gate_id]["do"])
            if router == "finder":
                self.assertIn("Photo contextuelle", steps[gate]["do"])
                self.assertIn("../linkedin-image-photo", steps[route]["do"])
                self.assertIn("../linkedin-image-meme", steps[route]["do"])
            else:
                self.assertNotIn("Photo contextuelle", steps[gate]["do"])
                self.assertIn("../linkedin-image-meme-caption", steps[route]["do"])
                self.assertIn("different subjects", text)
            for page in ("README.md", "README.fr.md"):
                for name in ("linkedin-image-photo", "linkedin-image-meme-caption"):
                    self.assertIn(f"skills/{name}/{page}#install", (ROOT / page).read_text())
                    self.assertIn(f"../{name}/{page}", (folder / page).read_text())


class ImageInfographicTest(unittest.TestCase):
    NAME='linkedin-image-infographic'
    def test_skill_rules(self):
        text=(ROOT/'skills'/self.NAME/'SKILL.md').read_text()
        for needle in ('Never invent a number','punchline','never copied','AskUserQuestion','1080×1350','Back to the image type','references/playbook.md'):
            self.assertIn(needle,text)
        variants=(ROOT/'skills'/self.NAME/'references/variants.md').read_text()
        for variant in ('**Comparison**','**Before and after**','**Iceberg**'):
            self.assertIn(variant,variants)
    def test_shares_the_playbook_guide_with_image_finder(self):
        self.assertEqual((ROOT/'skills'/self.NAME/'references/playbook.md').read_bytes(),(ROOT/'skills/linkedin-image-finder/references/playbook.md').read_bytes())
    def test_readmes_linked_and_french_clean(self):
        for readme in ('README.md','README.fr.md'):
            self.assertIn(f'skills/{self.NAME}/{readme}',(ROOT/readme).read_text())
            self.assertIn(f'skills/linkedin-image-meme/{readme}',(ROOT/readme).read_text())
        for path in ('skills/linkedin-image-infographic/README.fr.md','skills/linkedin-image-meme/README.fr.md','README.fr.md'):
            self.assertNotIn('\u2014',(ROOT/path).read_text(),path)

class WinningLayoutsTest(unittest.TestCase):
    SKILLS=('linkedin-image-finder','linkedin-image-meme','linkedin-image-infographic')
    def test_playbook_guide_documents_winning_layouts(self):
        text=(ROOT/'skills/linkedin-image-finder/references/playbook.md').read_text()
        self.assertIn('## Winning layouts (apply by default)',text)
        self.assertIn('without asking again',text)
    def test_panel_catalogue_is_shared_and_lists_layouts(self):
        source=ROOT/'skills/linkedin-image-finder/references/panels.md'
        for name in self.SKILLS[1:]:
            self.assertEqual((ROOT/'skills'/name/'references/panels.md').read_bytes(),source.read_bytes(),name)
        text=source.read_text()
        for layout in ('**3 stacked panels**','**Object + reaction staircase**','**2 stacked panels**','**2×2 grid**','**Text on top + reaction below**','**2 parallel columns + full-width punchline**','**Single image**','## Too busy'):
            self.assertIn(layout,text)
    def test_skills_apply_winning_layouts_without_asking(self):
        for name in self.SKILLS:
            text=(ROOT/'skills'/name/'SKILL.md').read_text()
            self.assertIn('Winning layouts',text,name)
            self.assertIn('references/panels.md',text,name)
    def test_proposal_table_columns(self):
        for name in self.SKILLS:
            text=(ROOT/'skills'/name/'SKILL.md').read_text()
            for column in ('Thumbnail','Layout','Panel 1','Panel 2','Panel 3','Punchline','Why'):
                self.assertIn(column,text,(name,column))
            self.assertIn('never as a bare list',text,name)
            if name!='linkedin-image-meme':
                self.assertIn('real punchline',text,name)
        # The meme specialists quote the post's sentence carrying the punchline in the Why column.
        for name in ('linkedin-image-meme-programmerhumor','linkedin-image-meme-imgflip','linkedin-image-meme-human'):
            self.assertIn("the post's sentence that carries the punchline",(ROOT/'skills'/name/'SKILL.md').read_text(),name)
    def test_meme_ranks_by_layout_on_variable_layout_sources(self):
        # Image Meme routes the sources; each source specialist ranks by layout.
        for name in ('linkedin-image-meme-programmerhumor','linkedin-image-meme-imgflip'):
            text=(ROOT/'skills'/name/'SKILL.md').read_text()
            self.assertIn('## Rank by layout',text,name)
            self.assertIn('single-block',text,name)
            self.assertIn('Winning layouts',text,name)
    def test_infographic_has_panel_variants(self):
        variants=(ROOT/'skills/linkedin-image-infographic/references/variants.md').read_text()
        for variant in ('**2 stacked panels**','**2×2 grid**'):
            self.assertIn(variant,variants)

class PerformanceReviewTest(unittest.TestCase):
    def test_package_has_its_update_helper_and_no_private_data(self):
        name='linkedin-performance-review'
        with tempfile.TemporaryDirectory() as tmp:
            a=package_skill(name,Path(tmp)/'a.zip')
            b=package_skill(name,Path(tmp)/'b.zip')
            self.assertEqual(a.read_bytes(),b.read_bytes())
            with zipfile.ZipFile(a) as z:
                self.assertEqual(z.namelist(),archive_names(name,['SKILL.md','references/process.md']))
                text=z.read(f'{name}/SKILL.md').decode()
        self.assertRegex(text, r'version: "0\.1\.0-preview\.(2[0-9]|[3-9][0-9])"')
        self.assertIn('Read-only',text)

    def test_image_finder_playbook_stays_private(self):
        text=(ROOT/'skills/linkedin-image-finder/references/playbook.md').read_text()
        self.assertIn('~/.config/barakasocial/visual-playbook.md',text)
        self.assertIn('never package it',text)
