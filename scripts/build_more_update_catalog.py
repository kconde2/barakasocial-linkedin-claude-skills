"""Build more-updates.json, the catalog of the skills outside updates.json and image-updates.json.

Published helpers of the two older families reject a whole catalog naming a skill outside their
allowlist, so these skills get their own catalog, helper copy (scripts/more_skill_updates.py, shipped as
scripts/skill_updates.py) and cache (~/.cache/barakasocial/more-skill-updates).

    python3 scripts/build_more_update_catalog.py --archives dist            # candidate: dist/more-updates.json
    python3 scripts/build_more_update_catalog.py --archives dist --verify-published   # public catalog
"""
import argparse
import json
from pathlib import Path
import zipfile

import build_update_catalog as builder
import more_skill_updates as updater
from package_skill import ROOT

PUBLIC = ROOT / "more-updates.json"
HELPER = ROOT / "scripts/more_skill_updates.py"


def family_skills():
    """Family skills whose source ships this family's helper and its update workflow reference."""
    helper = HELPER.read_bytes()
    names = []
    for name in updater.SKILLS:
        source = ROOT / "skills" / name
        shipped = source / "scripts/skill_updates.py"
        if shipped.exists() and shipped.read_bytes() == helper and (source / "references/updates.md").exists():
            names.append(name)
    return tuple(names)


def check_archive(name, path):
    """Refuse a ZIP that would leave its installation without the checker."""
    with zipfile.ZipFile(path) as archive:
        entries = set(archive.namelist())
        helper = f"{name}/scripts/skill_updates.py"
        if helper not in entries or archive.read(helper) != HELPER.read_bytes():
            raise ValueError(f"{name}.zip lacks this family's update helper")
        if f"{name}/references/updates.md" not in entries:
            raise ValueError(f"{name}.zip lacks references/updates.md")


def build(previous, archives, verify_published=False, skills=None):
    skills = family_skills() if skills is None else tuple(skills)
    unknown = [name for name in skills if name not in updater.SKILLS]
    if unknown:
        raise ValueError("Not in the more-updates.json family: " + ", ".join(unknown))
    for name in skills:
        check_archive(name, Path(archives) / f"{name}.zip")
    return builder.build_family(previous, Path(archives), verify_published, skills,
                                updater.read_identity, updater.validate_catalog, updater.unpack)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--verify-published", action="store_true")
    parser.add_argument("--archives", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    previous = json.loads(PUBLIC.read_text()) if PUBLIC.exists() else {"schema_version": 1, "skills": {}}
    result = build(previous, args.archives, args.verify_published)
    output = PUBLIC if args.verify_published else ROOT / "dist/more-updates.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(output)


if __name__ == "__main__":
    main()
