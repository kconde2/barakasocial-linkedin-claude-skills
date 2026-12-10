"""Publish one skills release end to end, stopping at the first error.

    python3 scripts/release.py 0.1.0-preview.20 --title "LinkedIn skills preview.20: ..." --notes-file ~/notes.md
    python3 scripts/release.py 0.1.0-preview.20 --dry-run

Steps: (a) checks (clean main up to date with origin, tests, release absent, skills at this version,
release notes for catalogue skills) (b) empty dist/ and package only the skills whose SKILL.md has this
version (c) gh release create with exactly those ZIPs (d) wait for the assets, activate updates.json,
image-updates.json and more-updates.json with --verify-published, check the other ZIPs, rebuild
public-skills.json (e) point the
ZIP links of the READMEs and docs/guide*.md to the new tag (f) tests, commit, push (g) summary.
--dry-run runs (a) and (b), builds the candidate catalogues and prints the rest without publishing.
--resume skips (c) when the release already exists with exactly the expected assets (after a failure in d to g).
Publish only on Kaba's explicit request.
"""
import argparse
import importlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time

from package_skill import ROOT, package_skill
from skill_updates import REPOSITORY, digest, version_key
import build_public_manifest as manifest

LINK = re.compile(r"\[(?P<label>[^\]]*)\]\((?P<base>" + re.escape(REPOSITORY)
                  + r"/releases/download/)v(?P<version>[^/)]+)/(?P<skill>[a-z0-9-]+)\.zip\)")
# Sentences of the installation guides that name the shared version of the five legacy skills.
LEGACY_SENTENCES = (re.compile(r"(All five skills are on )preview\.\d+"),
                    re.compile(r"(Les cinq skills sont en )preview\.\d+"))
COMMIT = "chore(skills): activate verified {version} catalogues, manifest and download links"


class ReleaseError(Exception):
    pass


def run(*command, check=True, capture=True):
    result = subprocess.run(command, cwd=ROOT, text=True, capture_output=capture)
    if check and result.returncode != 0:
        detail = (result.stderr or result.stdout or "").strip() if capture else ""
        raise ReleaseError(f"command failed: {' '.join(command)}\n{detail}")
    return result


def step(title):
    print(f"\n== {title}")


def catalogue_skills():
    """Skills of updates.json, image-updates.json and more-updates.json."""
    from skill_updates import SKILLS as legacy
    builder = importlib.import_module("build_update_catalog")
    notes = dict(builder.RELEASE_NOTES)
    image = importlib.import_module("build_image_update_catalog").SKILLS
    more = importlib.import_module("build_more_update_catalog").family_skills()
    return tuple(legacy), tuple(image), tuple(more), notes


def unpublished_more_skills(more, released):
    """more-updates.json skills whose source version is neither in this release nor already in that catalog.

    Their published ZIP predates the helper: building the catalog would fail after the release exists."""
    path = ROOT / "more-updates.json"
    catalog = json.loads(path.read_text()) if path.exists() else {"skills": {}}
    return [name for name in more if name not in released
            and manifest.source_version(name) not in catalog["skills"].get(name, {}).get("releases", {})]


def preview_label(version):
    match = re.search(r"preview\.\d+$", version)
    return match[0] if match else version


def update_links(text, skills, version):
    """Point the ZIP links of the given skills to version; other links (old names) stay untouched."""
    label = preview_label(version)

    def replace(match):
        if match["skill"] not in skills:
            return match[0]
        new_label = re.sub(r"preview\.\d+", label, match["label"])
        return f"[{new_label}]({match['base']}v{version}/{match['skill']}.zip)"

    return LINK.sub(replace, text)


def update_legacy_sentence(text, version):
    for pattern in LEGACY_SENTENCES:
        text = pattern.sub(lambda m: m[1] + preview_label(version), text)
    return text


def link_files():
    return [ROOT / "README.md", ROOT / "README.fr.md", *sorted((ROOT / "docs").glob("guide*.md")),
            *sorted((ROOT / "skills").glob("*/README*.md"))]


def check_repository():
    if run("git", "status", "--porcelain").stdout.strip():
        raise ReleaseError("the working tree is not clean: commit or stash first")
    branch = run("git", "branch", "--show-current").stdout.strip()
    if branch != "main":
        raise ReleaseError(f"current branch is {branch or 'detached'}, not main")
    run("git", "fetch", "-q", "origin", "main")
    head, remote = (run("git", "rev-parse", ref).stdout.strip() for ref in ("HEAD", "origin/main"))
    if head != remote:
        raise ReleaseError("main is not identical to origin/main: pull or push first")


def run_tests():
    result = run(sys.executable, "-m", "unittest", "discover", "-s", "tests", "-p", "test_*.py", check=False)
    if result.returncode != 0:
        raise ReleaseError("tests failed:\n" + result.stderr[-3000:])
    print(result.stderr.strip().splitlines()[-3] if result.stderr.strip() else "tests OK")


def release_assets(tag):
    """Asset names of an existing release, or None when it does not exist."""
    result = run("gh", "release", "view", tag, "--json", "assets", check=False)
    if result.returncode == 0:
        return sorted(asset["name"] for asset in json.loads(result.stdout)["assets"])
    if "not found" in (result.stderr or "").lower():
        return None
    raise ReleaseError("gh release view failed: " + (result.stderr or "").strip())


def wait_for_assets(version, archives, attempts=20, delay=15):
    pending = dict(archives)
    for attempt in range(attempts):
        for name, path in list(pending.items()):
            try:
                data = manifest.download(manifest.asset_url(name, version))
            except OSError:
                data = None
            if data is not None:
                if digest(data) != digest(path.read_bytes()):
                    raise ReleaseError(f"published {name}.zip differs from dist/{name}.zip")
                del pending[name]
        if not pending:
            return
        print(f"waiting for {', '.join(sorted(pending))} ({attempt + 1}/{attempts})")
        time.sleep(delay)
    raise ReleaseError("assets still not downloadable: " + ", ".join(sorted(pending)))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("version", help="for example 0.1.0-preview.20 (without the leading v)")
    parser.add_argument("--notes-file", type=Path, help="French release notes (Markdown)")
    parser.add_argument("--title", help="release title, for example \"LinkedIn skills preview.20: ...\"")
    parser.add_argument("--dry-run", action="store_true", help="checks and packaging only, publish nothing")
    parser.add_argument("--resume", action="store_true", help="the release exists already: continue after it")
    args = parser.parse_args()
    version = args.version.removeprefix("v")
    tag = f"v{version}"
    try:
        version_key(version)
    except ValueError:
        parser.error("unsupported version: " + version)
    if not args.dry_run and not args.resume and (not args.notes_file or not args.title):
        parser.error("--notes-file and --title are required to publish")
    notes = None
    if args.notes_file:
        notes = args.notes_file.expanduser().read_text(encoding="utf-8")
        if not notes.strip():
            parser.error("the notes file is empty")

    try:
        step("a. Checks")
        check_repository()
        print("git: clean main, identical to origin/main")
        all_skills = manifest.skill_names()
        released = [name for name in all_skills if manifest.source_version(name) == version]
        if not released:
            raise ReleaseError(f"no skill has version {version} in its SKILL.md")
        print("skills at this version: " + ", ".join(released))
        existing = release_assets(tag)
        if existing is not None and not args.resume:
            raise ReleaseError(f"release {tag} already exists ({len(existing)} assets): published archives are immutable")
        if existing is None and args.resume:
            raise ReleaseError(f"--resume needs an existing release {tag}")
        expected = sorted(f"{name}.zip" for name in released)
        if args.resume and existing != expected:
            raise ReleaseError(f"release {tag} assets {existing} differ from the expected {expected}")
        legacy, image, more, release_notes = catalogue_skills()
        missing = [name for name in (*legacy, *image, *more)
                   if name in released and (name, version) not in release_notes]
        if missing:
            raise ReleaseError("add a note to RELEASE_NOTES in scripts/build_update_catalog.py for: "
                               + ", ".join(f"({name!r}, {version!r})" for name in missing))
        stale = unpublished_more_skills(more, released)
        if stale:
            raise ReleaseError("bump to " + version + " (their published ZIP has no update helper, so "
                               "more-updates.json cannot list it): " + ", ".join(stale))
        run_tests()

        step("b. Packaging")
        dist = ROOT / "dist"
        shutil.rmtree(dist, ignore_errors=True)
        dist.mkdir()
        archives = {name: package_skill(name, dist / f"{name}.zip") for name in released}
        for name, path in archives.items():
            print(f"dist/{path.name}  sha256 {digest(path.read_bytes())}")
        with tempfile.TemporaryDirectory() as staging_folder:
            # The catalogue builders need every catalogue skill; unchanged ones must rebuild byte-identical
            # archives. They stay outside dist/ so no old or unrelated ZIP can be uploaded.
            staging = Path(staging_folder)
            for name in (*legacy, *image, *more):
                package_skill(name, staging / f"{name}.zip")
            run(sys.executable, "scripts/build_update_catalog.py", "--archives", str(staging))
            run(sys.executable, "scripts/build_image_update_catalog.py", "--archives", str(staging))
            run(sys.executable, "scripts/build_more_update_catalog.py", "--archives", str(staging))
            print("candidate catalogues: dist/updates.json, dist/image-updates.json, dist/more-updates.json")
            outside = [name for name in released if name not in (*legacy, *image, *more)]

            if args.dry_run:
                step("Dry run: would do next")
                if args.resume:
                    print(f"c. skipped: {tag} exists with exactly these assets")
                else:
                    print(f"c. gh release create {tag} --target main --prerelease --title {args.title or '<title>'!r} "
                          f"--notes-file {args.notes_file or '<notes>'} " + " ".join(f"dist/{n}" for n in expected))
                print("d. wait for the assets, then --verify-published for updates.json ("
                      + ", ".join(n for n in released if n in legacy) + ") and image-updates.json ("
                      + ", ".join(n for n in released if n in image) + ") and more-updates.json ("
                      + ", ".join(n for n in released if n in more) + "), sha256 check of "
                      + (", ".join(outside) or "no other ZIP") + ", rebuild public-skills.json")
                print("e. ZIP links to " + tag + " in READMEs and docs/guide*.md for the skills above")
                print(f"f. tests, commit {COMMIT.format(version=version)!r}, push to main")
                return

            if not args.resume:
                step("c. GitHub release")
                with tempfile.NamedTemporaryFile("w", suffix=".md", encoding="utf-8", delete=False) as handle:
                    handle.write(notes)
                run("gh", "release", "create", tag, "--target", "main", "--prerelease", "--title", args.title,
                    "--notes-file", handle.name, *(str(path) for path in archives.values()))
                Path(handle.name).unlink()
                existing = release_assets(tag)
                if existing != expected:
                    raise ReleaseError(f"release {tag} assets {existing} differ from the expected {expected}")
            print(f"release {tag}: " + ", ".join(expected))

            step("d. Verification and catalogues")
            wait_for_assets(version, archives)
            run(sys.executable, "scripts/build_update_catalog.py", "--archives", str(staging),
                "--verify-published", "--output", "updates.json")
            run(sys.executable, "scripts/build_image_update_catalog.py", "--archives", str(staging),
                "--verify-published")
            run(sys.executable, "scripts/build_more_update_catalog.py", "--archives", str(staging),
                "--verify-published")
        print("updates.json, image-updates.json and more-updates.json activated from verified downloads")
        print("ZIPs outside the catalogues verified: " + (", ".join(outside) or "none"))
        print(run(sys.executable, "scripts/build_public_manifest.py", "--verify-published").stdout.strip())

        step("e. Download links")
        changed = []
        for path in link_files():
            text = path.read_text(encoding="utf-8")
            updated = update_links(text, set(released), version)
            if path.parent.name == "docs" and all(name in released for name in legacy):
                updated = update_legacy_sentence(updated, version)
            if updated != text:
                path.write_text(updated, encoding="utf-8")
                changed.append(path.relative_to(ROOT).as_posix())
        print("\n".join(changed) or "no link to change")

        step("f. Tests, commit, push")
        run_tests()
        run("git", "add", "-u")
        run("git", "add", "public-skills.json", "more-updates.json")
        if run("git", "diff", "--cached", "--quiet", check=False).returncode == 0:
            print("nothing to commit")
        else:
            run("git", "commit", "-q", "-m", COMMIT.format(version=version))
            run("git", "push", "-q", "origin", "main")
            print(run("git", "log", "--oneline", "-1").stdout.strip())

        step("g. Summary")
        print(f"release: {REPOSITORY}/releases/tag/{tag}")
        print("published skills: " + ", ".join(released))
        print("updates.json: " + (", ".join(n for n in released if n in legacy) or "unchanged"))
        print("image-updates.json: " + (", ".join(n for n in released if n in image) or "unchanged"))
        print("more-updates.json: " + (", ".join(n for n in released if n in more) or "unchanged"))
        print("public-skills.json: " + ", ".join(released) + " -> " + version)
    except ReleaseError as error:
        sys.exit(f"\nerror: {error}")


if __name__ == "__main__":
    main()
