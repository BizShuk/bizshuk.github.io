"""Check a .post.md file against each platform's hard limits. Exit 1 on any violation."""

import re
import sys
from pathlib import Path

import yaml

# title: the first text line is a separate title field with its own limit
LIMITS = {
    "Instagram": {"text": 2200, "tags": 5, "images": 10, "needs_image": True},
    "Threads": {"text": 500, "tags": 1, "images": 20, "needs_image": False},
    "RedNote": {"title": 20, "text": 1000, "tags": 10, "images": 18, "needs_image": True},
    "TikTok": {"title": 90, "text": 4000, "images": 35, "needs_image": True},
    "Substack / Medium": {"tags": 0, "needs_image": False, "markdown": True},
}
LONG_FORM = "Substack / Medium"
MAX_TOPICS = 5
# Top level is the default language (zh-Hant); `en` holds only the overrides.
REQUIRED = ("title", "description", "slug", "date", "tags", "image")
TRANSLATED = ("title", "description", "tags")
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
IMAGE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
PLACEHOLDER = re.compile(r"<!--\s*image:.*?-->", re.S)
TAG = re.compile(r"(?<!\S)#[^\s#]+")
MARKDOWN = re.compile(r"\*\*|^#{1,6}\s|\[[^\]]+\]\([^)]+\)", re.M)


def length(platform, text):
    if platform != "Threads":
        return len(text)
    # Threads counts emoji as UTF-8 bytes; joiners and variation selectors belong to emoji.
    return sum(
        len(c.encode()) if ord(c) >= 0x1F000 or 0x2600 <= ord(c) <= 0x27BF or c in "\u200d\ufe0f" else 1
        for c in text
    )


def check(platform, post, base):
    limit = LIMITS[platform]
    errors = []
    images = IMAGE.findall(post)
    placeholders = PLACEHOLDER.findall(post)
    text = PLACEHOLDER.sub("", IMAGE.sub("", post)).strip()

    for path in images:
        if not (base / path).is_file():
            errors.append(f"image not found: {path}")
    count = len(images) + len(placeholders)
    if count > limit.get("images", count):
        errors.append(f"{count} images > {limit['images']}")
    if limit["needs_image"] and count == 0:
        errors.append("needs an image or an <!-- image: ... --> placeholder")

    if not text:
        errors.append("no text")
    if not limit.get("markdown") and MARKDOWN.search(text):
        errors.append("Markdown syntax in copy")
    tags = len(TAG.findall(text))
    if tags > limit.get("tags", tags):
        errors.append(f"{tags} hashtags > {limit['tags']}")
    if "title" in limit:
        title, _, text = text.partition("\n")
        if len(title) > limit["title"]:
            errors.append(f"title {len(title)} > {limit['title']}")
    size = length(platform, text.strip())
    if size > limit.get("text", size):
        errors.append(f"text {size} > {limit['text']}")
    return size, tags, len(images), len(placeholders), errors


def check_frontmatter(raw, base):
    try:
        meta = yaml.safe_load(raw)
    except yaml.YAMLError as e:
        return [f"invalid YAML: {e}"]
    if not isinstance(meta, dict) or not isinstance(meta.get("en"), dict):
        return ["needs top-level fields and an `en` mapping"]
    en = meta["en"]
    errors = [f"missing {k}" for k in REQUIRED if not meta.get(k)]
    errors += [f"en must override {k}" for k in TRANSLATED if not en.get(k)]
    errors += [f"unknown en field: {k}" for k in en if k not in (*REQUIRED, "canonical_url")]
    if bool(meta.get("canonical_url")) != bool(en.get("canonical_url")):
        errors.append("canonical_url must be set for both languages or neither")
    elif meta.get("canonical_url") and meta["canonical_url"] == en["canonical_url"]:
        errors.append("en.canonical_url must differ from canonical_url")
    for name, fields in (("", meta), ("en.", en)):
        tags = fields.get("tags")
        if tags and (not isinstance(tags, list) or len(tags) > MAX_TOPICS):
            errors.append(f"{name}tags must be a list of at most {MAX_TOPICS}")
        if fields.get("image") and not (base / str(fields["image"])).is_file():
            errors.append(f"{name}image not found: {fields['image']}")
    return errors


def main(path):
    content = path.read_text(encoding="utf-8")
    failed = False
    frontmatter = FRONTMATTER.match(content)
    if frontmatter:
        content = content[frontmatter.end():]
        errors = check_frontmatter(frontmatter[1], path.parent)
        failed |= bool(errors)
        print(f"{'FAIL' if errors else 'OK  '} frontmatter" + "".join(f"\n       {e}" for e in errors))
    elif re.search(rf"^## +{LONG_FORM}\s*$", content, re.M):
        print("FAIL long-form needs frontmatter")
        failed = True
    head, *sections = re.split(r"^## +", content, flags=re.M)
    if head.strip() or not sections:
        print("FAIL file must contain only frontmatter and H2 platform sections")
        failed = True
    for section in sections:
        platform, _, body = section.partition("\n")
        platform = platform.strip()
        if platform not in LIMITS:
            print(f"FAIL unknown platform: {platform}")
            failed = True
            continue
        for i, post in enumerate(re.split(r"^---\s*$", body, flags=re.M), 1):
            size, tags, images, missing, errors = check(platform, post, path.parent)
            failed |= bool(errors)
            print(
                f"{'FAIL' if errors else 'OK  '} {platform} #{i}: "
                f"{size} chars, {tags} tags, {images} images, {missing} missing"
                + "".join(f"\n       {e}" for e in errors)
            )
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: check_post.py <file.post.md>")
    sys.exit(main(Path(sys.argv[1])))
