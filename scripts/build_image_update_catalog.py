"""Build the isolated visual-skills catalog without breaking preview.14 clients."""
import argparse
import json
from pathlib import Path
import build_update_catalog as builder
import image_skill_updates as updater
from package_skill import ROOT

# Reuse packaging verification with the visual family's own strict allowlist.
# Only skills that ship the helper and whose names published clients accept get catalogue entries.
PUBLISHED_ALLOWLIST = ('linkedin-image-finder', 'linkedin-meme-finder')
SKILLS = tuple(name for name in PUBLISHED_ALLOWLIST
               if (ROOT / 'skills' / name / 'scripts/skill_updates.py').exists())


def build(previous, archives, verify_published=False):
    # Explicit family arguments: importing this module no longer changes build_update_catalog.
    return builder.build_family(previous, archives, verify_published, SKILLS,
                                updater.read_identity, updater.validate_catalog, updater.unpack)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify-published', action='store_true')
    parser.add_argument('--archives', type=Path, default=ROOT / 'dist')
    args = parser.parse_args()
    public = ROOT / 'image-updates.json'
    previous = json.loads(public.read_text()) if public.exists() else {'schema_version': 1, 'skills': {}}
    result = build(previous, args.archives, args.verify_published)
    # Preview.16 records kept their historical note; newer notes come from builder.RELEASE_NOTES.
    output = public if args.verify_published else ROOT / 'dist/image-updates.json'
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(output)

if __name__ == '__main__':
    main()
