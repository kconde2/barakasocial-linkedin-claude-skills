"""Which skills ship the workflow lock, shared by the packaging tests.

A locked skill ships scripts/flow.py (identical engine), its own scripts/flow.json and
references/flow-map.md (generated from it by scripts/build_flow_diagrams.py).
A locked skill that produces post text also ships scripts/check_post.py and
references/reviewer.md. test_flow_diagrams.py checks these lists against the files.
"""

LOCKED = (
    "linkedin-angle-finder",
    "linkedin-comment-writer",
    "linkedin-comment-writer-external",
    "linkedin-comment-writer-own",
    "linkedin-comment-writer-reply",
    "linkedin-hook-generator",
    "linkedin-image-finder",
    "linkedin-image-infographic",
    "linkedin-image-meme",
    "linkedin-image-meme-caption",
    "linkedin-image-meme-human",
    "linkedin-image-meme-imgflip",
    "linkedin-image-meme-programmerhumor",
    "linkedin-image-photo",
    "linkedin-onboarding",
    "linkedin-performance-review",
    "linkedin-post-analyzer",
    "linkedin-post-compare-top",
    "linkedin-post-writer",
    "linkedin-post-writer-from-image",
    "linkedin-post-writer-sales",
    "linkedin-preferences",
    "linkedin-profile-optimizer",
    "linkedin-takeaway-line",
)

WITH_TEXT_CHECK = (
    "linkedin-comment-writer-external",
    "linkedin-comment-writer-own",
    "linkedin-comment-writer-reply",
    "linkedin-hook-generator",
    "linkedin-post-analyzer",
    "linkedin-post-writer",
    "linkedin-post-writer-from-image",
    "linkedin-post-writer-sales",
    "linkedin-profile-optimizer",
    "linkedin-takeaway-line",
)

NOT_LOCKED = ("linkedin-topic-finder",)


def lock_files(name):
    """Paths, relative to the skill folder, that the workflow lock adds to its archive."""
    files = []
    if name in LOCKED:
        files += ["references/flow-map.md", "scripts/flow.json", "scripts/flow.py"]
    if name in WITH_TEXT_CHECK:
        files += ["references/reviewer.md", "scripts/check_post.py"]
    if name.startswith("linkedin-comment-writer"):
        files += ["scripts/comments.py"]
    return files


# Skills of the third update family (more-updates.json): each ships references/updates.md and
# scripts/skill_updates.py, a copy of scripts/more_skill_updates.py (checked in test_more_updates.py).
MORE_UPDATES = (
    "linkedin-angle-finder",
    "linkedin-comment-writer",
    "linkedin-comment-writer-external",
    "linkedin-comment-writer-own",
    "linkedin-comment-writer-reply",
    "linkedin-image-infographic",
    "linkedin-image-meme",
    "linkedin-image-meme-caption",
    "linkedin-image-meme-human",
    "linkedin-image-meme-imgflip",
    "linkedin-image-meme-programmerhumor",
    "linkedin-image-photo",
    "linkedin-onboarding",
    "linkedin-performance-review",
    "linkedin-post-compare-top",
    "linkedin-post-writer-from-image",
    "linkedin-post-writer-sales",
    "linkedin-preferences",
    "linkedin-takeaway-line",
)


def update_files(name):
    """Paths the more-updates.json family adds to its archive."""
    return ["references/updates.md", "scripts/skill_updates.py"] if name in MORE_UPDATES else []


def archive_names(name, files):
    """Expected sorted ZIP entries: the skill's own files plus its workflow lock and update files."""
    if name in ('linkedin-topic-finder', 'linkedin-angle-finder', 'linkedin-post-writer', 'linkedin-post-writer-from-image'):
        files = [*files, 'references/discovery.md']
    if name == 'linkedin-post-writer':
        files = [*files, 'references/guided.md']
    return sorted(f"{name}/{path}" for path in [*files, *lock_files(name), *update_files(name)])
