#!/usr/bin/env python3
"""Verify the SEO curriculum's files, catalog, teaching contract, and links."""

from __future__ import annotations

import ast
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]

CHAPTER_NAME_RE = re.compile(
    r"^(?P<version>\d+\.\d+\.\d+)-.+\.md$"
)
EVIDENCE_LAB_NAME_RE = re.compile(
    r"^\d+\.\d+\.\d+-(?P<slug>[a-z0-9-]+)-evidence-lab\.md$"
)
CATALOG_ROW_RE = re.compile(
    r"^\|\s*`(?P<version>\d+\.\d+\.\d+)`\s*"
    r"\|\s*\[(?P<title>[^\]]+)\]\((?P<link>[^)]+)\)\s*"
    r"\|\s*(?P<level>[^|]+?)\s*\|"
)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
INLINE_LINK_RE = re.compile(r"!?\[[^\]\n]*\]\(([^)\n]+)\)")
REFERENCE_LINK_RE = re.compile(r"^\s{0,3}\[[^\]\n]+\]:\s*(\S+)")
INLINE_CODE_RE = re.compile(r"(`+).*?\1")
STEP_HEADING_RE = re.compile(
    r"^#{2,4}\s+步驟\s+(?P<number>\d+)"
    r"(?:\s+\(Step\s+\d+\))?\s*[：:].+$"
)
MERMAID_PIPE_LABEL_RE = re.compile(
    r"(?:-->|-\.\->|==>|--o|--x)\s*\|(?P<label>[^|]+)\|"
)
MERMAID_INLINE_LABEL_RE = re.compile(
    r"(?:--|-\.\s*|==)\s+(?P<label>.+?\S)\s+(?:-->|-\.\->|==>)"
)

REQUIRED_NONEMPTY_FILES = (
    "README.md",
    "CLAUDE.md",
    "README.todo",
    "docs/terminology.md",
)

DECLARED_LAB_FIXTURE_FILES = {
    "international-seo": frozenset(
        {
            "registry.csv",
            "responses.csv",
            "hreflang.csv",
            "sitemap.txt",
            "requests.csv",
        }
    ),
    "crawl-log": frozenset(
        {
            "crawler-registry.csv",
            "requests.csv",
            "baseline.csv",
        }
    ),
    "structured-data": frozenset(
        {
            "pages.json",
            "claims.csv",
            "validator-matrix.csv",
        }
    ),
    "javascript-seo": frozenset(
        {
            "routes.json",
            "claims.csv",
            "assets.csv",
            "boundary.csv",
        }
    ),
    "core-web-vitals": frozenset(
        {
            "observations.csv",
            "windows.csv",
            "budgets.csv",
            "claims.csv",
        }
    ),
    "ai-search": frozenset(
        {
            "frames.csv",
            "qualifications.csv",
            "responses.csv",
            "attributions.csv",
            "outcomes.csv",
            "source-matrix.csv",
            "claims.csv",
        }
    ),
    "site-migration": frozenset(
        {
            "stages.csv",
            "url-map.csv",
            "http-observations.csv",
            "internal-links.csv",
            "sitemap-entries.csv",
            "crawl-events.csv",
            "claims.csv",
        }
    ),
}

REQUIRED_CHAPTER_METADATA = (
    "版本",
    "層級",
    "前置章節",
    "下一步",
)

REQUIRED_CHAPTER_SECTIONS = (
    "本章成果",
    "章末檢核",
    "參考來源",
)

REQUIRED_HANDS_ON_LABELS = (
    "執行目的",
    "操作",
    "預期結果",
    "失敗處理",
    "證據產物",
)


def markdown_files() -> list[Path]:
    """Return project Markdown files without relying on a fixed curriculum size."""
    return sorted(
        path
        for path in ROOT.rglob("*.md")
        if ".git" not in path.parts and path.is_file()
    )


def chapter_files() -> list[Path]:
    """Discover versioned curriculum chapters at the project root."""
    return sorted(
        path
        for path in ROOT.glob("*.md")
        if path.is_file() and CHAPTER_NAME_RE.fullmatch(path.name)
    )


def evidence_lab_chapters() -> list[Path]:
    """Discover root chapters whose filename declares an evidence lab."""
    return sorted(
        path
        for path in ROOT.glob("*-evidence-lab.md")
        if path.is_file() and EVIDENCE_LAB_NAME_RE.fullmatch(path.name)
    )


def lab_slug(path: Path) -> str:
    """Return the lab directory slug encoded by an evidence-lab chapter."""
    match = EVIDENCE_LAB_NAME_RE.fullmatch(path.name)
    if match is None:
        raise ValueError(f"not an evidence-lab chapter: {path.name}")
    return match.group("slug")


def markdown_views(
    text: str,
) -> tuple[list[tuple[int, str]], list[tuple[int, str]]]:
    """Return lines outside code fences and lines inside Mermaid fences."""
    prose: list[tuple[int, str]] = []
    mermaid: list[tuple[int, str]] = []
    fence_character = ""
    fence_length = 0
    fence_language = ""

    for line_number, line in enumerate(text.splitlines(), start=1):
        if fence_character:
            closing = re.fullmatch(
                rf"\s{{0,3}}{re.escape(fence_character)}"
                rf"{{{fence_length},}}\s*",
                line,
            )
            if closing:
                fence_character = ""
                fence_length = 0
                fence_language = ""
            elif fence_language == "mermaid":
                mermaid.append((line_number, line))
            continue

        opening = re.match(r"^\s{0,3}(`{3,}|~{3,})(.*)$", line)
        if opening:
            marker = opening.group(1)
            fence_character = marker[0]
            fence_length = len(marker)
            info = opening.group(2).strip()
            fence_language = info.split(maxsplit=1)[0].lower() if info else ""
            continue

        prose.append((line_number, line))

    return prose, mermaid


def prose_text(text: str) -> str:
    """Replace fenced lines with blanks while preserving step boundaries."""
    prose, _ = markdown_views(text)
    lines = [""] * len(text.splitlines())
    for line_number, line in prose:
        lines[line_number - 1] = line
    return "\n".join(lines)


def clean_heading(heading: str) -> str:
    """Remove closing hashes and an optional numeric section prefix."""
    heading = re.sub(r"\s+#+\s*$", "", heading).strip()
    return re.sub(r"^\d+(?:\.\d+)*\.\s+", "", heading).strip()


def link_destination(raw_target: str) -> str:
    """Remove optional Markdown title syntax from a link destination."""
    target = raw_target.strip()
    if target.startswith("<"):
        closing = target.find(">")
        return target[1:closing] if closing != -1 else target
    return target.split(maxsplit=1)[0]


def local_link_path(source: Path, raw_target: str) -> Path | None:
    """Resolve a local Markdown destination, ignoring URLs and pure anchors."""
    destination = link_destination(raw_target)
    if not destination or destination.startswith("#"):
        return None

    parsed = urlsplit(destination)
    if parsed.scheme or parsed.netloc or destination.startswith("//"):
        return None

    decoded_path = unquote(parsed.path)
    if not decoded_path:
        return None
    if decoded_path.startswith("/"):
        return (ROOT / decoded_path.lstrip("/")).resolve()
    return (source.parent / decoded_path).resolve()


def iter_link_targets(text: str) -> list[tuple[int, str]]:
    """Extract inline and reference-definition links outside fenced code."""
    targets: list[tuple[int, str]] = []
    prose, _ = markdown_views(text)
    for line_number, line in prose:
        targets.extend(
            (line_number, match.group(1))
            for match in INLINE_LINK_RE.finditer(line)
        )
        reference = REFERENCE_LINK_RE.match(line)
        if reference:
            targets.append((line_number, reference.group(1)))
    return targets


def check_required_files(errors: list[str]) -> None:
    for relative in REQUIRED_NONEMPTY_FILES:
        path = ROOT / relative
        if not path.is_file():
            errors.append(f"缺少必要檔案：{relative}")
            continue
        if not path.read_text(encoding="utf-8").strip():
            errors.append(f"必要檔案不可為空：{relative}")

    agents = ROOT / "AGENTS.md"
    if not agents.is_symlink():
        errors.append("AGENTS.md 必須是指向 CLAUDE.md 的相對符號連結")
    else:
        try:
            target = agents.readlink()
        except OSError as error:
            errors.append(f"無法讀取 AGENTS.md 符號連結：{error}")
        else:
            if target != Path("CLAUDE.md"):
                errors.append(
                    "AGENTS.md 必須直接指向 CLAUDE.md，"
                    f"目前指向：{target}"
                )
            if not agents.exists():
                errors.append("AGENTS.md 的符號連結目標不存在")

    memory = ROOT / "docs" / "memory"
    if not memory.is_dir():
        errors.append("缺少必要目錄：docs/memory")
    else:
        memory_files = [
            path
            for path in memory.rglob("*.md")
            if path.is_file() and path.read_text(encoding="utf-8").strip()
        ]
        if not memory_files:
            errors.append("docs/memory 必須至少包含一份非空 Markdown")

    lab_chapters = evidence_lab_chapters()
    chapter_slugs = {lab_slug(path) for path in lab_chapters}
    if not chapter_slugs:
        errors.append("至少需要一個根目錄 evidence lab 章節")

    labs_root = ROOT / "labs"
    directory_slugs = (
        {
            path.name
            for path in labs_root.iterdir()
            if path.is_dir() and not path.name.startswith(".")
        }
        if labs_root.is_dir()
        else set()
    )
    for slug in sorted(chapter_slugs - directory_slugs):
        errors.append(f"evidence lab 章節缺少 lab 目錄：labs/{slug}")
    for slug in sorted(directory_slugs - chapter_slugs):
        errors.append(f"lab 目錄缺少根章節：labs/{slug}")

    for lab_name in sorted(chapter_slugs):
        required_assets = [
            Path("labs") / lab_name / "README.md",
            Path("labs")
            / lab_name
            / "expected"
            / "broken-diagnostics.txt",
            Path("labs")
            / lab_name
            / "templates"
            / "evidence-bundle.md",
            Path("scripts")
            / f"verify_{lab_name.replace('-', '_')}_lab.py",
        ]
        verifier_relative = required_assets[-1]
        verifier_path = ROOT / verifier_relative
        verifier_text = (
            verifier_path.read_text(encoding="utf-8")
            if verifier_path.is_file()
            else ""
        )
        if "--evidence-bundle" in verifier_text:
            required_assets.extend(
                (
                    Path("labs")
                    / lab_name
                    / "templates"
                    / "evidence-bundle-example.md",
                    Path("labs")
                    / lab_name
                    / "expected"
                    / "blank-bundle-diagnostics.txt",
                )
            )
        for relative in required_assets:
            path = ROOT / relative
            if not path.is_file():
                errors.append(f"缺少 evidence lab 介面：{relative}")
            elif not path.read_bytes():
                errors.append(f"evidence lab 介面不可為空：{relative}")

        expected_directory = ROOT / "labs" / lab_name / "expected"
        expected_files = (
            [
                path
                for path in expected_directory.iterdir()
                if path.is_file() and path.read_bytes()
            ]
            if expected_directory.is_dir()
            else []
        )
        if not expected_files:
            errors.append(f"evidence lab expected 目錄不可為空：labs/{lab_name}")

        declared_files = DECLARED_LAB_FIXTURE_FILES.get(lab_name)
        fixture_root = ROOT / "labs" / lab_name / "fixtures"
        observed_sets: dict[str, frozenset[str]] = {}
        for fixture_name in ("broken", "fixed", "rollback"):
            fixture_directory = fixture_root / fixture_name
            if not fixture_directory.is_dir():
                errors.append(
                    "缺少 lab fixture 目錄："
                    f"{fixture_directory.relative_to(ROOT)}"
                )
                continue

            observed = frozenset(
                path.name for path in fixture_directory.iterdir() if path.is_file()
            )
            observed_sets[fixture_name] = observed
            if not observed:
                errors.append(
                    "lab fixture 目錄不可為空："
                    f"{fixture_directory.relative_to(ROOT)}"
                )
            for filename in sorted(observed):
                path = fixture_directory / filename
                if not path.read_bytes():
                    errors.append(
                        "lab fixture 不可為空："
                        f"{path.relative_to(ROOT)}"
                    )

            if declared_files is not None:
                for filename in sorted(declared_files - observed):
                    relative = (
                        Path("labs")
                        / lab_name
                        / "fixtures"
                        / fixture_name
                        / filename
                    )
                    errors.append(f"缺少 lab fixture：{relative}")
                for filename in sorted(observed - declared_files):
                    relative = fixture_directory.relative_to(ROOT) / filename
                    errors.append(f"lab fixture 含未宣告項目：{relative}")

        if set(observed_sets) == {"broken", "fixed", "rollback"}:
            fixed_set = observed_sets["fixed"]
            for fixture_name in ("broken", "rollback"):
                if observed_sets[fixture_name] != fixed_set:
                    errors.append(
                        f"{lab_name} 的 {fixture_name} fixture 檔案集合"
                        "必須與 fixed 完全相同"
                    )


def check_catalog(errors: list[str], chapters: list[Path]) -> None:
    readme = ROOT / "README.md"
    if not readme.is_file():
        return

    discovered = {path.resolve(): path for path in chapters}
    catalog: dict[Path, list[int]] = {}
    catalog_versions: dict[str, list[int]] = {}
    text = readme.read_text(encoding="utf-8")

    for line_number, line in enumerate(text.splitlines(), start=1):
        row = CATALOG_ROW_RE.match(line)
        if row is None:
            continue
        target = local_link_path(readme, row.group("link"))
        version = row.group("version")
        catalog_versions.setdefault(version, []).append(line_number)
        if target is None or not CHAPTER_NAME_RE.fullmatch(target.name):
            errors.append(
                f"README.md:{line_number} 的 catalog link 不是根章節："
                f"{row.group('link')}"
            )
            continue

        catalog.setdefault(target, []).append(line_number)
        chapter = discovered.get(target)
        if chapter is None:
            continue

        filename_match = CHAPTER_NAME_RE.fullmatch(chapter.name)
        if filename_match and filename_match.group("version") != version:
            errors.append(
                f"README.md:{line_number} 的 catalog 版本 {version} "
                f"與檔名 {chapter.name} 不一致"
            )

        chapter_text = chapter.read_text(encoding="utf-8")
        first_line = chapter_text.splitlines()[0] if chapter_text else ""
        expected_prefix = f"# {version} — "
        if first_line.startswith(expected_prefix):
            chapter_title = first_line.removeprefix(expected_prefix).strip()
            if row.group("title").strip() != chapter_title:
                errors.append(
                    f"README.md:{line_number} 的 catalog 章名 "
                    f"`{row.group('title').strip()}` 與 {chapter.name} H1 "
                    f"`{chapter_title}` 不一致"
                )

        level = re.search(r"(?m)^層級：\s*(?P<level>.+?)\s*$", chapter_text)
        if level is not None:
            chapter_level = level.group("level").strip().strip("`")
            if row.group("level").strip().strip("`") != chapter_level:
                errors.append(
                    f"README.md:{line_number} 的 catalog 層級 "
                    f"`{row.group('level').strip()}` 與 {chapter.name} "
                    f"`{chapter_level}` 不一致"
                )

    missing = sorted(
        path.relative_to(ROOT)
        for resolved, path in discovered.items()
        if resolved not in catalog
    )
    extra = sorted(
        target
        for target in catalog
        if target not in discovered
    )

    for path in missing:
        errors.append(f"README catalog 缺少根章節：{path}")
    for path in extra:
        try:
            relative = path.relative_to(ROOT)
        except ValueError:
            relative = path
        errors.append(f"README catalog 含非根章節目標：{relative}")

    for target, line_numbers in sorted(
        catalog.items(), key=lambda item: str(item[0])
    ):
        if len(line_numbers) > 1:
            rendered = "、".join(str(number) for number in line_numbers)
            errors.append(
                f"README catalog 重複列出 {target.name}：行 {rendered}"
            )
    for version, line_numbers in sorted(catalog_versions.items()):
        if len(line_numbers) > 1:
            rendered = "、".join(str(number) for number in line_numbers)
            errors.append(
                f"README catalog 版本 {version} 重複：行 {rendered}"
            )


def check_fixture_schema_parity(errors: list[str]) -> None:
    """Keep fixture headers aligned with every document that republishes them."""
    terminology_path = ROOT / "docs" / "terminology.md"
    if not terminology_path.is_file():
        return
    terminology_lines = set(
        terminology_path.read_text(encoding="utf-8").splitlines()
    )

    for chapter in evidence_lab_chapters():
        slug = lab_slug(chapter)
        fixed_directory = ROOT / "labs" / slug / "fixtures" / "fixed"
        if not fixed_directory.is_dir():
            continue

        chapter_text = chapter.read_text(encoding="utf-8")
        chapter_lines = set(chapter_text.splitlines())
        chapter_republishes_headers = bool(
            re.search(r"(?im)^#{2,4}\s+.*exact headers?\s*$", chapter_text)
        )

        readme = ROOT / "labs" / slug / "README.md"
        readme_text = (
            readme.read_text(encoding="utf-8") if readme.is_file() else ""
        )
        readme_lines = set(readme_text.splitlines())
        readme_republishes_headers = bool(
            re.search(r"(?i)\bexact header order\b", readme_text)
        )

        for csv_path in sorted(fixed_directory.glob("*.csv")):
            lines = csv_path.read_text(encoding="utf-8").splitlines()
            if not lines:
                continue
            header = lines[0]
            relative = csv_path.relative_to(ROOT)
            if header not in terminology_lines:
                errors.append(
                    f"{relative} 的 exact header 未同步至 docs/terminology.md"
                )
            if chapter_republishes_headers and header not in chapter_lines:
                errors.append(
                    f"{relative} 的 exact header 未同步至 {chapter.name}"
                )
            if readme_republishes_headers and header not in readme_lines:
                errors.append(
                    f"{relative} 的 exact header 未同步至 "
                    f"labs/{slug}/README.md"
                )


def check_diagnostic_taxonomy(errors: list[str]) -> None:
    """Require every literal verifier diagnostic to have a terminology owner."""
    terminology_path = ROOT / "docs" / "terminology.md"
    if not terminology_path.is_file():
        return
    terminology = terminology_path.read_text(encoding="utf-8")
    declared_prefixes = {
        match.group("prefix").removesuffix("*")
        for match in re.finditer(
            r"(?m)^\|\s*`(?P<prefix>[A-Z][A-Z0-9_]*\*)`\s*\|",
            terminology,
        )
    }

    for verifier in sorted((ROOT / "scripts").glob("verify_*_lab.py")):
        try:
            tree = ast.parse(verifier.read_text(encoding="utf-8"))
        except (OSError, SyntaxError) as error:
            errors.append(
                f"{verifier.relative_to(ROOT)} 無法解析 diagnostic taxonomy："
                f"{error}"
            )
            continue

        codes = {
            node.args[0].value
            for node in ast.walk(tree)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "diagnostic"
            and node.args
            and isinstance(node.args[0], ast.Constant)
            and isinstance(node.args[0].value, str)
        }
        for code in sorted(codes):
            if not any(code.startswith(prefix) for prefix in declared_prefixes):
                errors.append(
                    f"{verifier.relative_to(ROOT)} 的 diagnostic `{code}` "
                    "未登錄於 docs/terminology.md"
                )


def check_chapter_contract(errors: list[str], chapters: list[Path]) -> None:
    versions: dict[str, list[Path]] = {}
    for path in chapters:
        match = CHAPTER_NAME_RE.fullmatch(path.name)
        if match is None:
            continue
        version = match.group("version")
        versions.setdefault(version, []).append(path)

    for version, paths in sorted(versions.items()):
        if len(paths) > 1:
            names = "、".join(path.name for path in paths)
            errors.append(f"根章節版本重複：{version}（{names}）")

    if not chapters:
        errors.append("找不到任何根目錄版本化章節")
        return

    for path in chapters:
        match = CHAPTER_NAME_RE.fullmatch(path.name)
        if match is None:
            continue
        version = match.group("version")
        text = path.read_text(encoding="utf-8")
        prose, _ = markdown_views(text)
        relative = path.relative_to(ROOT)
        nonempty = [(number, line) for number, line in prose if line.strip()]

        if not nonempty or not nonempty[0][1].startswith(f"# {version} —"):
            errors.append(f"{relative} 的 H1 必須以 `# {version} —` 開頭")

        h1_lines = [
            (number, line)
            for number, line in prose
            if re.match(r"^#\s+", line)
        ]
        if len(h1_lines) != 1:
            errors.append(f"{relative} 必須且只能有一個 H1")

        first_h2 = next(
            (index for index, (_, line) in enumerate(prose) if line.startswith("## ")),
            len(prose),
        )
        opening = "\n".join(line for _, line in prose[:first_h2])
        for field in REQUIRED_CHAPTER_METADATA:
            if not re.search(rf"(?m)^{re.escape(field)}：", opening):
                errors.append(f"{relative} 缺少開頭欄位：{field}：")

        version_field = re.search(
            r"(?m)^版本：\s*`?(?P<version>\d+\.\d+\.\d+)`?\s*$",
            opening,
        )
        if version_field is None:
            errors.append(
                f"{relative} 的版本欄位必須是 semantic version：{version}"
            )
        elif version_field.group("version") != version:
            errors.append(
                f"{relative} 的版本欄位為 {version_field.group('version')}，"
                f"應與檔名 {version} 一致"
            )

        section_names = {
            clean_heading(heading.group(2))
            for _, line in prose
            if (heading := HEADING_RE.match(line))
            and len(heading.group(1)) == 2
        }
        for section in REQUIRED_CHAPTER_SECTIONS:
            if section not in section_names:
                errors.append(f"{relative} 缺少 H2 章節：{section}")


def check_hands_on_steps(errors: list[str]) -> None:
    paths = evidence_lab_chapters()
    if not paths:
        errors.append("至少需要一個根目錄 evidence lab 章節")
        return

    for path in paths:
        text = prose_text(path.read_text(encoding="utf-8"))
        lines = text.splitlines()
        starts: list[tuple[int, int, int]] = []
        for index, line in enumerate(lines):
            match = STEP_HEADING_RE.match(line)
            if match:
                starts.append(
                    (
                        index,
                        len(line) - len(line.lstrip("#")),
                        int(match.group("number")),
                    )
                )

        if not starts:
            errors.append(f"{path.name} 至少需要一個符合格式的 hands-on 步驟")
            continue

        for start, level, number in starts:
            end = len(lines)
            for candidate in range(start + 1, len(lines)):
                heading = HEADING_RE.match(lines[candidate])
                if heading and len(heading.group(1)) <= level:
                    end = candidate
                    break
            block = "\n".join(lines[start:end])
            for label in REQUIRED_HANDS_ON_LABELS:
                if label not in block:
                    errors.append(
                        f"{path.name} 的步驟 {number} 缺少 `{label}`"
                    )


def check_local_links(errors: list[str]) -> None:
    for path in markdown_files():
        text = path.read_text(encoding="utf-8")
        relative = path.relative_to(ROOT)
        for line_number, raw_target in iter_link_targets(text):
            target = local_link_path(path, raw_target)
            if target is not None and not target.exists():
                errors.append(
                    f"{relative}:{line_number} 的本地連結不存在："
                    f"{link_destination(raw_target)}"
                )


def check_markdown_style(errors: list[str]) -> None:
    for path in markdown_files():
        text = path.read_text(encoding="utf-8")
        relative = path.relative_to(ROOT)
        prose, mermaid = markdown_views(text)

        for line_number, line in enumerate(text.splitlines(), start=1):
            if line.rstrip(" \t") != line:
                errors.append(f"{relative}:{line_number} 有尾端空白")

        h2_occurrences: dict[str, list[int]] = {}
        for line_number, line in prose:
            without_code = INLINE_CODE_RE.sub("", line)
            if re.search(r"(?<!\\)(?:\*\*|__)", without_code):
                errors.append(f"{relative}:{line_number} 使用 Markdown 粗體")

            heading = HEADING_RE.match(line)
            if heading and len(heading.group(1)) == 2:
                normalized = re.sub(
                    r"\s+",
                    " ",
                    re.sub(r"\s+#+\s*$", "", heading.group(2)).strip(),
                )
                h2_occurrences.setdefault(normalized, []).append(line_number)

        for heading, line_numbers in h2_occurrences.items():
            if len(line_numbers) > 1:
                rendered_lines = "、".join(str(number) for number in line_numbers)
                errors.append(
                    f"{relative} 的 H2 `{heading}` 重複於行 {rendered_lines}"
                )

        for line_number, line in mermaid:
            if line.lstrip().startswith("%%"):
                continue
            for match in MERMAID_PIPE_LABEL_RE.finditer(line):
                label = match.group("label").strip()
                if not (
                    len(label) >= 2
                    and label.startswith('"')
                    and label.endswith('"')
                ):
                    errors.append(
                        f"{relative}:{line_number} 的 Mermaid 邊線文字"
                        "必須使用雙引號"
                    )
            for match in MERMAID_INLINE_LABEL_RE.finditer(line):
                label = match.group("label").strip()
                if not (
                    len(label) >= 2
                    and label.startswith('"')
                    and label.endswith('"')
                ):
                    errors.append(
                        f"{relative}:{line_number} 的 Mermaid 邊線文字"
                        "必須使用雙引號"
                    )


def main() -> int:
    errors: list[str] = []
    chapters = chapter_files()

    check_required_files(errors)
    check_catalog(errors, chapters)
    check_fixture_schema_parity(errors)
    check_diagnostic_taxonomy(errors)
    check_chapter_contract(errors, chapters)
    check_hands_on_steps(errors)
    check_local_links(errors)
    check_markdown_style(errors)

    unique_errors = list(dict.fromkeys(errors))
    if unique_errors:
        print("SEO 教材驗證失敗：", file=sys.stderr)
        for error in unique_errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(
        "SEO 教材驗證通過："
        f"{len(chapters)} 篇根章節、"
        f"{len(markdown_files())} 份 Markdown、"
        f"{len(evidence_lab_chapters())} 個 evidence lab 契約完整。"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
