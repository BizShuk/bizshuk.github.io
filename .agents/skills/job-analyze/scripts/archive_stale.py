#!/usr/bin/env python3
"""archive_stale.py - move JD files to jd/archived/<company>/ when in a non-successful final state or older than N months.

JD files are pkg/resume/jd/<company>/<stem>.html with front matter inside <details class="frontmatter"><pre><code>.
Companion files that share the JD stem (<stem>.coverletter.* and <stem>.resume.*, the job-analyze Customize output)
are not JDs themselves; they move together with their JD so the set stays aligned.
"""
import argparse
import calendar
import datetime
import html
import os
import re
import subprocess
import sys

REPO = os.path.expanduser("~/projects/product/bizshuk.github.io")
JD_DIR = os.path.join(REPO, "pkg", "resume", "jd")
DATE_KEYS = ("created", "fetched")
ACTIVE_STATUSES = {"applied", "screening", "interviewing", "offer"}
FINAL_NON_SUCCESS_STATUSES = {"rejected", "withdrawn", "closed"}
COMPANION_MARKS = (".coverletter.", ".resume.")
FRONT_MATTER_RE = re.compile(r'<details class="frontmatter">.*?<code>(.*?)</code>', re.S)


def months_ago(today, months):
    month = today.month - months
    year = today.year
    while month <= 0:
        month += 12
        year -= 1
    day = min(today.day, calendar.monthrange(year, month)[1])
    return datetime.date(year, month, day)


def front_matter_date(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    match = FRONT_MATTER_RE.search(text)
    if not match:
        return None, None, None
    fields = dict(re.findall(r"^(\w+):\s*(.*)$", html.unescape(match.group(1)), re.M))
    status = fields.get("status", "").strip().strip('"')
    for key in DATE_KEYS:
        value = fields.get(key, "").strip().strip('"')
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
            return key, datetime.date.fromisoformat(value), status
    return None, None, status


def is_tracked(path):
    result = subprocess.run(
        ["git", "-C", REPO, "ls-files", "--error-unmatch", path],
        capture_output=True,
    )
    return result.returncode == 0


def move(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if is_tracked(src):
        subprocess.run(["git", "-C", REPO, "mv", src, dst], check=True)
    else:
        os.rename(src, dst)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--months", type=int, default=3)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    if not os.path.isdir(REPO):
        print(f"ERROR: repo not found: {REPO}", file=sys.stderr)
        return 1

    cutoff = months_ago(datetime.date.today(), args.months)
    print(f"cutoff: {cutoff} (created before this date is archived)")

    for company in sorted(os.listdir(JD_DIR)):
        company_dir = os.path.join(JD_DIR, company)
        if company in ("archive", "archived", "xingyun") or not os.path.isdir(company_dir):
            continue
        for name in sorted(os.listdir(company_dir)):
            if not name.endswith(".html") or name == "index.html" or name.startswith("_"):
                continue
            if any(mark in name for mark in COMPANION_MARKS):
                continue
            src = os.path.join(company_dir, name)
            key, date, status = front_matter_date(src)
            if status in FINAL_NON_SUCCESS_STATUSES:
                reason = f"status={status}"
            else:
                if date is None:
                    print(f"SKIP no-date: {src}")
                    continue
                if date >= cutoff:
                    continue
                if status in ACTIVE_STATUSES:
                    print(f"SKIP active status={status}: {src}")
                    continue
                reason = f"{key}={date}"
            dst = os.path.join(JD_DIR, "archived", company, name)
            if os.path.exists(dst):
                print(f"SKIP exists: {dst}")
                continue
            print(f"ARCHIVE {reason}: {src} -> {dst}")
            if not args.dry_run:
                move(src, dst)
            stem = name[: -len(".html")]
            for companion_name in sorted(os.listdir(company_dir)):
                if not any(companion_name.startswith(stem + mark) for mark in COMPANION_MARKS):
                    continue
                companion = os.path.join(company_dir, companion_name)
                companion_dst = os.path.join(JD_DIR, "archived", company, companion_name)
                print(f"ARCHIVE companion: {companion} -> {companion_dst}")
                if not args.dry_run:
                    move(companion, companion_dst)
        if not args.dry_run and os.path.isdir(company_dir) and not os.listdir(company_dir):
            os.rmdir(company_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
