"""Build public-skills.json: the published version of each skill, read by the application's public pages.

Without --verify-published, write an offline candidate with the source versions to dist/public-skills.json.
With --verify-published, write public-skills.json at the repository root. Each skill gets its source version
when the release asset answers 200 with the exact bytes of the archive rebuilt from source; otherwise it keeps
its previously published version, checked to answer 200. A skill with no published version is left out.
Python standard library only.
"""
import argparse
import json
from pathlib import Path
import re
import sys
import tempfile
import urllib.error
import urllib.request

from package_skill import ROOT, package_skill
from skill_updates import REPOSITORY, digest, version_key

PUBLIC = ROOT / "public-skills.json"
CANDIDATE = ROOT / "dist" / "public-skills.json"
MAX_BYTES = 8 * 1024 * 1024


def skill_names():
    return sorted(p.name for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").is_file())


def source_version(name):
    text = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
    match = re.search(r'^  version: "([^"]+)"$', text, re.M)
    if not match:
        raise ValueError("Missing version in SKILL.md: " + name)
    version_key(match[1])
    return match[1]


def asset_url(name, version):
    return f"{REPOSITORY}/releases/download/v{version}/{name}.zip"


def download(url):
    """Return the asset bytes, or None when GitHub answers 404."""
    request = urllib.request.Request(url, headers={"User-Agent": "BarakaSocial-public-manifest/1"})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            if response.status != 200 or not response.url.startswith("https://"):
                raise ValueError(f"Unexpected answer {response.status} for {url}")
            data = response.read(MAX_BYTES + 1)
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return None
        raise
    if len(data) > MAX_BYTES:
        raise ValueError("Download too large: " + url)
    return data


def validate_manifest(data, names=None):
    if set(data) != {"schema_version", "skills"} or data["schema_version"] != 1 or not isinstance(data["skills"], dict):
        raise ValueError("Invalid public manifest")
    for name, item in data["skills"].items():
        if names is not None and name not in names:
            raise ValueError("Unknown skill in public manifest: " + name)
        if not isinstance(item, dict) or set(item) != {"version"}:
            raise ValueError("Invalid public manifest entry: " + name)
        version_key(item["version"])
    return data


def build(previous, verify_published=False, fetch=download, log=print):
    names = skill_names()
    previous_skills = previous.get("skills", {}) if previous else {}
    skills = {}
    with tempfile.TemporaryDirectory() as folder:
        for name in names:
            version = source_version(name)
            if not verify_published:
                skills[name] = {"version": version}
                continue
            local = package_skill(name, Path(folder) / f"{name}.zip").read_bytes()
            remote = fetch(asset_url(name, version))
            if remote is not None:
                if digest(remote) != digest(local):
                    raise ValueError(f"Published ZIP differs from source for {name} {version}: bump the version")
                skills[name] = {"version": version}
                log(f"{name}: {version} (published, bytes verified)")
                continue
            earlier = previous_skills.get(name, {}).get("version")
            if not earlier:
                log(f"{name}: source {version} not published and no earlier version, left out")
                continue
            if version_key(earlier) > version_key(version):
                raise ValueError(f"Manifest version {earlier} is newer than source {version} for {name}")
            if fetch(asset_url(name, earlier)) is None:
                raise ValueError(f"Earlier published ZIP missing for {name} {earlier}")
            skills[name] = {"version": earlier}
            log(f"{name}: {earlier} kept (source {version} not published yet)")
    return validate_manifest({"schema_version": 1, "skills": skills}, set(names))


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--verify-published", action="store_true")
    args = parser.parse_args()
    previous = json.loads(PUBLIC.read_text(encoding="utf-8")) if PUBLIC.exists() else None
    try:
        result = build(previous, args.verify_published)
    except (ValueError, OSError) as error:
        sys.exit(f"error: {error}")
    output = PUBLIC if args.verify_published else CANDIDATE
    write(output, result)
    print(output)
