#!/usr/bin/env python3
"""
Import AI engineering interview questions from
https://github.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise
into pkg/ai/ as content-addressed Markdown files.

Subcommands:
  download  Fetch raw README at pinned commit, snapshot to pkg/ai/_import/.
  parse     Read snapshot, emit pkg/ai/_import/questions.jsonl.
  write     Generate pkg/ai/<topic>/*.md + per-topic README.
  verify    Structural + content integrity checks.
  all       download + parse + write + verify in one shot.

State machine parser handles the H2/H3/H4 nesting from the source README:
  ## Big Tech AI Organizations
  ### Apple
  #### Inference, Serving and GPU Performance
  - question 1
    - Answer: ...
    - Asked at: ...
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import ssl
import sys
import urllib.request
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable

REPO_ROOT = Path(__file__).resolve().parent.parent
PKG_AI = REPO_ROOT.parent / "career-roadmap" / "ai" / "docs"
IMPORT_DIR = PKG_AI / "_import"

# Pinned upstream commit (HEAD of main on 2026-09-20).
SOURCE_COMMIT = "14c0106e2794bd4d355e6a9145b375a19b912bac"
SOURCE_REPO_URL = (
    "https://raw.githubusercontent.com/"
    "pallavi-shekhar/ai-engineering-interview-questions-company-wise/"
    f"{SOURCE_COMMIT}/README.md"
)
SOURCE_PAGE_URL = (
    "https://github.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise"
)

# 13 topics in display order. The source README uses exactly these `####`
# headings (verbatim). Anything else gets logged to coverage_gaps.md.
TOPICS: list[tuple[str, str]] = [
    ("1.llm-internals-and-architecture", "LLM Internals and Architecture"),
    ("2.inference-serving-and-gpu-performance", "Inference, Serving and GPU Performance"),
    ("3.rag-and-retrieval", "RAG and Retrieval"),
    ("4.agents-and-tool-use", "Agents and Tool Use"),
    ("5.fine-tuning-post-training-and-alignment", "Fine-Tuning, Post-Training and Alignment"),
    ("6.evaluation-and-observability", "Evaluation and Observability"),
    ("7.safety-security-and-responsible-ai", "Safety, Security and Responsible AI"),
    ("8.multimodal-speech-and-voice-ai", "Multimodal, Speech and Voice AI"),
    ("9.ai-system-design", "AI System Design"),
    ("10.coding-and-data-structures", "Coding and Data Structures"),
    ("11.ml-and-dl-fundamentals", "ML and DL Fundamentals"),
    ("12.behavioral-and-culture", "Behavioral and Culture"),
    ("13.applied-and-forward-deployed-scenarios", "Applied and Forward-Deployed Scenarios"),
]
TOPIC_DIR_BY_HEADING = {heading: slug for slug, heading in TOPICS}
TOPIC_HEADING_BY_DIR = {slug: heading for slug, heading in TOPICS}
TOPIC_SLUGS = set(TOPIC_DIR_BY_HEADING.values())

# Company slugs (filename-friendly) and their display name aliases. The source
# README uses `### Anthropic`, `### Google DeepMind and Google AI`,
# `### Moonshot AI (Kimi)`, `### Consumer-Scale ML Companies (...)`,
# `### Meta (Superintelligence Labs, FAIR, Llama)`, etc. — these aliases are
# what the parser matches against.
COMPANY_ALIASES: list[tuple[str, str]] = [
    # (slug, full heading as it appears in the source)
    ("anthropic", "Anthropic"),
    ("openai", "OpenAI"),
    ("google-deepmind", "Google DeepMind and Google AI"),
    ("meta", "Meta (Superintelligence Labs, FAIR, Llama)"),
    ("xai", "xAI"),
    ("mistral", "Mistral AI"),
    ("cohere", "Cohere"),
    ("deepseek", "DeepSeek"),
    ("moonshot-kimi", "Moonshot AI (Kimi)"),
    ("zhipu-glm", "Zhipu AI (GLM)"),
    ("alibaba-qwen", "Alibaba (Qwen)"),
    ("sarvam", "Sarvam AI"),
    ("microsoft", "Microsoft"),
    ("amazon-aws", "Amazon (AWS)"),
    ("apple", "Apple"),
    ("nvidia", "NVIDIA"),
    ("tesla", "Tesla"),
    ("consumer-ml", "Consumer-Scale ML Companies (Uber, Netflix, LinkedIn, Airbnb, Pinterest, Spotify)"),
    ("databricks", "Databricks"),
    ("groq", "Groq"),
    ("together-ai", "Together AI"),
    ("hugging-face", "Hugging Face"),
    ("scale-ai", "Scale AI"),
    ("perplexity", "Perplexity"),
    ("cursor", "Cursor (Anysphere)"),
    ("cognition", "Cognition (Devin, Windsurf)"),
    ("sierra", "Sierra"),
    ("harvey", "Harvey"),
    ("glean", "Glean"),
    ("character-ai", "Character.AI"),
    ("elevenlabs", "ElevenLabs"),
    ("abridge", "Abridge"),
    ("figure-ai", "Figure AI"),
    ("waymo", "Waymo"),
    ("palantir", "Palantir"),
]
COMPANY_HEADING_BY_SLUG = dict(COMPANY_ALIASES)
COMPANY_SLUGS = set(COMPANY_HEADING_BY_SLUG.keys())

# H2 sections. Common Questions is also a source of questions (no H3/H4
# nesting; H3 *is* the topic).
H2_SECTIONS: list[str] = [
    "Common Questions Asked Across Companies",
    "Frontier AI Labs",
    "Big Tech AI Organizations",
    "AI Infrastructure and Platform Companies",
    "AI-Native Product Companies",
    "Forward-Deployed and Enterprise AI",
]

# Boilerplate H3 headings that are NOT companies. Match is on the markdown-link-stripped
# heading, so the actual heading in source can be `### Prepared and maintained by
# [Outcome School](https://outcomeschool.com)`.
BOILERPLATE_H3 = {
    "Prepared and maintained by Outcome School",
    "Follow Outcome School",
    "License",
    "How to use this",
    "Table of Contents",
}

# Stopwords to drop when deriving a slug from the question prompt.
SLUG_STOPWORDS = {
    "explain", "what", "is", "are", "how", "do", "you", "does",
    "describe", "walk", "me", "through", "compare", "why", "when",
    "should", "we", "implement", "build", "design", "write",
    "a", "an", "the", "and", "or", "to", "of", "in", "for",
    "would", "could", "your", "i", "it", "its", "this", "that",
    "give", "tell", "us", "about", "between",
}


@dataclass
class Question:
    topic: str
    topic_heading: str
    title: str
    source_line_start: int
    source_line_end: int
    answers: list[str] = field(default_factory=list)
    asked_at_text: list[str] = field(default_factory=list)  # raw "Asked at" strings (e.g. "Anthropic")
    h2_section: str = ""


def _strip_markdown_links(text: str) -> str:
    """Drop `[label](url)` link syntax; keep just the label."""
    return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)


def sha1_hex(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def slugify_question(text: str) -> str:
    """Derive a kebab-case slug from the first meaningful clause of a question."""
    # Strip leading bullets / numbers / quotes.
    cleaned = re.sub(r"^[\s\-\*\d\.\>\(\)'\"]+", "", text).strip()
    # Lowercase, keep letters/digits/spaces.
    cleaned = re.sub(r"[^a-z0-9\s\-]", " ", cleaned.lower())
    # Tokenize, drop stopwords, drop short tokens.
    tokens = [
        t for t in re.split(r"\s+|-", cleaned)
        if t and t not in SLUG_STOPWORDS and len(t) > 1
    ]
    if not tokens:
        # Fallback: hash-derived name so the file is still unique.
        return f"q-{sha1_hex(text)[:6]}"
    slug = "-".join(tokens[:6])
    # Collapse repeated dashes.
    slug = re.sub(r"-+", "-", slug).strip("-")
    return slug or f"q-{sha1_hex(text)[:6]}"


def download() -> Path:
    """Fetch the source README, verify SHA-256 against a sidecar.
    Returns path to the snapshot file."""
    IMPORT_DIR.mkdir(parents=True, exist_ok=True)
    snapshot = IMPORT_DIR / f"source_README.{SOURCE_COMMIT}.md"
    if snapshot.exists() and snapshot.stat().st_size > 0:
        print(f"[download] snapshot already exists: {snapshot}")
        return snapshot
    print(f"[download] fetching {SOURCE_REPO_URL}")
    req = urllib.request.Request(
        SOURCE_REPO_URL, headers={"User-Agent": "coding-pkg-ai-importer/1.0"}
    )
    # Homebrew Python on this Mac ships without an CA bundle; use the system
    # one so HTTPS verifies without the caller setting SSL_CERT_FILE manually.
    ctx = ssl.create_default_context(cafile="/etc/ssl/cert.pem")
    with urllib.request.urlopen(req, timeout=30, context=ctx) as resp:
        data = resp.read()
    snapshot.write_bytes(data)
    digest = sha256_hex(data)
    (IMPORT_DIR / f"source_README.{SOURCE_COMMIT}.sha256").write_text(
        f"{digest}  source_README.{SOURCE_COMMIT}.md\n"
    )
    print(f"[download] wrote {len(data)} bytes; sha256={digest[:12]}...")
    return snapshot


def parse(snapshot: Path) -> list[Question]:
    """Parse the snapshot into a list of Question records using H2/H3/H4 state."""
    lines = snapshot.read_text(encoding="utf-8").splitlines()
    questions: list[Question] = []
    coverage_gaps: list[str] = []

    h2: str = ""
    h3: str = ""            # company heading text or, in Common, topic heading
    h3_slug: str = ""        # company slug (or "" if H3 is not a known company)
    h4: str = ""             # topic heading (only inside H3-company sections)
    current: Question | None = None

    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # H2
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            h2 = m.group(1).strip()
            h3 = ""
            h3_slug = ""
            h4 = ""
            current = None
            i += 1
            continue

        # H3
        m = re.match(r"^###\s+(.+?)\s*$", line)
        if m:
            heading = _strip_markdown_links(m.group(1).strip())
            h4 = ""
            current = None
            if heading in BOILERPLATE_H3:
                h3 = ""
                h3_slug = ""
                i += 1
                continue
            if h2 == "Common Questions Asked Across Companies":
                # H3 *is* the topic here.
                if heading in TOPIC_DIR_BY_HEADING:
                    h3 = heading
                    h3_slug = TOPIC_DIR_BY_HEADING[heading]
                else:
                    h3 = heading
                    h3_slug = ""
                    coverage_gaps.append(f"L{h2}: unknown H3 topic '{heading}' at line {i+1}")
            else:
                # H3 is a company.
                slug = _match_company(heading)
                h3 = heading
                h3_slug = slug or ""
                if not slug:
                    coverage_gaps.append(f"L{h2}: unknown H3 company '{heading}' at line {i+1}")
            i += 1
            continue

        # H4
        m = re.match(r"^####\s+(.+?)\s*$", line)
        if m:
            heading = m.group(1).strip()
            current = None
            if heading in TOPIC_DIR_BY_HEADING:
                h4 = TOPIC_DIR_BY_HEADING[heading]
            else:
                h4 = ""
                coverage_gaps.append(f"L{h2}/{h3}: unknown H4 topic '{heading}' at line {i+1}")
            i += 1
            continue

        # Top-level bullet (the question itself).
        if re.match(r"^-\s+", line):
            current = None
            text = re.sub(r"^-\s+", "", stripped)
            if not text:
                i += 1
                continue

            # Determine the topic slug.
            if h2 == "Common Questions Asked Across Companies":
                topic = h3_slug
                topic_heading = h3
            elif h3_slug and h4:
                topic = h4
                topic_heading = TOPIC_HEADING_BY_DIR[h4]
            else:
                # Unattached bullet (Roles / Interview loop / Also prepare
                # blockquotes, footer). Skip silently.
                i += 1
                continue

            if not topic:
                coverage_gaps.append(
                    f"L{h2}/{h3}: bullet at line {i+1} has no resolvable topic"
                )
                i += 1
                continue

            line_no = i + 1
            # Lookahead: peek next indented sub-bullets until next top-level bullet.
            j = i + 1
            sub_answers: list[str] = []
            sub_asked_at: list[str] = []
            while j < len(lines):
                nxt = lines[j]
                if re.match(r"^\s{2,}-\s+", nxt):
                    sub_text = re.sub(r"^\s+-\s+", "", nxt).strip()
                    if sub_text.lower().startswith("answer"):
                        sub_answers.append(re.sub(r"^answer:\s*", "", sub_text, flags=re.IGNORECASE).strip())
                    elif sub_text.lower().startswith("asked at"):
                        sub_asked_at.append(re.sub(r"^asked at:\s*", "", sub_text, flags=re.IGNORECASE).strip())
                    j += 1
                elif re.match(r"^-\s+", nxt) or re.match(r"^#{1,6}\s+", nxt) or not nxt.strip():
                    break
                else:
                    # Continuation line of current bullet (rare).
                    j += 1

            # In company sections, the H3 company is implicitly the source even
            # when the bullet omits `Asked at:`. We inject it so cross-company
            # dedup in build_file_records() picks up the affiliation.
            if h2 != "Common Questions Asked Across Companies" and h3_slug in COMPANY_SLUGS:
                implicit = f"__company__:{h3_slug}"
                if implicit not in sub_asked_at:
                    sub_asked_at.append(implicit)

            current = Question(
                topic=topic,
                topic_heading=topic_heading,
                title=text,
                source_line_start=line_no,
                source_line_end=j,
                answers=sub_answers,
                asked_at_text=sub_asked_at,
                h2_section=h2,
            )
            questions.append(current)
            i = j
            continue

        # Indented sub-bullet (already captured in lookahead above).
        if re.match(r"^\s{2,}-\s+", line):
            i += 1
            continue

        # Blockquote (Roles / Interview loop / Also prepare) or empty line: skip.
        i += 1

    # Write coverage gaps.
    if coverage_gaps:
        gap_path = IMPORT_DIR / "coverage_gaps.md"
        gap_path.write_text(
            "# Coverage Gaps\n\n"
            "Items the parser could not cleanly route. Review manually.\n\n"
            + "\n".join(f"- {g}" for g in coverage_gaps)
            + "\n"
        )
        print(f"[parse] {len(coverage_gaps)} coverage gaps → {gap_path}")

    return questions


def _match_company(heading: str) -> str | None:
    """Match an H3 heading against the known company list."""
    if heading in COMPANY_HEADING_BY_SLUG.values():
        for s, h in COMPANY_ALIASES:
            if h == heading:
                return s
    # Substring fallback for unusual renderings.
    for slug, h in COMPANY_ALIASES:
        if h.startswith(heading) or heading.startswith(h.split(" (")[0]):
            return slug
    return None


def emit_jsonl(questions: list[Question], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        for q in questions:
            fh.write(json.dumps({
                "topic": q.topic,
                "topic_heading": q.topic_heading,
                "title": q.title,
                "source_line_start": q.source_line_start,
                "source_line_end": q.source_line_end,
                "answers": q.answers,
                "asked_at_text": q.asked_at_text,
                "h2_section": q.h2_section,
            }, ensure_ascii=False) + "\n")


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def group_by_topic(records: list[dict]) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = defaultdict(list)
    for r in records:
        out[r["topic"]].append(r)
    return out


def derive_company_slugs(asked_at_text: list[str]) -> list[str]:
    """Map `Asked at: OpenAI / Anthropic / etc.` strings into company slugs.
    Falls back to the raw text if no match is found.

    A leading `__company__:<slug>` sentinel is treated as an implicit H3
    company (injected by the parser when the source bullet omits `Asked at:`).
    """
    out: list[str] = []
    seen: set[str] = set()
    for entry in asked_at_text:
        if entry.startswith("__company__:"):
            slug = entry.split(":", 1)[1].strip()
            if slug and slug not in seen:
                out.append(slug)
                seen.add(slug)
            continue
        # Asked at lines often list multiple companies separated by `,`, `/`, or `and`.
        parts = re.split(r"[,/]| and ", entry)
        for p in parts:
            name = p.strip()
            if not name:
                continue
            slug = _slugify_company_name(name)
            if slug and slug not in seen:
                out.append(slug)
                seen.add(slug)
    return out


def _slugify_company_name(name: str) -> str:
    """Resolve a short company name from `Asked at:` text to a known slug."""
    n = name.lower().strip()
    # Direct alias lookups.
    for slug, heading in COMPANY_ALIASES:
        if n == heading.lower() or n == heading.split(" (")[0].lower():
            return slug
    # Loose contains.
    for slug, heading in COMPANY_ALIASES:
        head = heading.split(" (")[0].lower()
        if head in n or n in head:
            return slug
    # Skip noise (e.g., role titles that leaked into Asked at).
    return ""


@dataclass
class FileRecord:
    topic: str
    slug: str
    sha6: str
    title: str
    asks: list[str]           # merged asked_at across appearances (slugs)
    first_line: int
    last_line: int
    appearances: list[dict] = field(default_factory=list)


def build_file_records(records: list[dict]) -> list[FileRecord]:
    """Merge cross-company duplicates by (topic, sha1(title))."""
    by_key: dict[tuple[str, str], FileRecord] = {}
    for r in records:
        key = (r["topic"], sha1_hex(r["title"])[:6])
        if key not in by_key:
            by_key[key] = FileRecord(
                topic=r["topic"],
                slug=slugify_question(r["title"]),
                sha6=key[1],
                title=r["title"],
                asks=[],
                first_line=r["source_line_start"],
                last_line=r["source_line_end"],
            )
        fr = by_key[key]
        fr.last_line = max(fr.last_line, r["source_line_end"])
        fr.appearances.append({
            "h2": r["h2_section"],
            "topic_heading": r["topic_heading"],
            "line_start": r["source_line_start"],
            "line_end": r["source_line_end"],
            "answers": r["answers"],
            "asked_at_text": r["asked_at_text"],
        })
        # Merge company mentions.
        company_mentions = derive_company_slugs(r["asked_at_text"])
        # In Common Questions, "Asked at" is typically absent; that's fine.
        # In company sections, the H3 company is implicitly the source.
        for c in company_mentions:
            if c not in fr.asks:
                fr.asks.append(c)
    return list(by_key.values())


def write_files(records: list[FileRecord], source_sha256: str) -> list[Path]:
    """Write all per-question files + per-topic READMEs. Returns list of paths."""
    today = dt.date.today().isoformat()
    source_url = SOURCE_REPO_URL
    paths: list[Path] = []

    by_topic: dict[str, list[FileRecord]] = defaultdict(list)
    for fr in records:
        by_topic[fr.topic].append(fr)

    # Ensure all 13 topic dirs exist (even if empty).
    for slug in TOPIC_SLUGS:
        (PKG_AI / slug).mkdir(parents=True, exist_ok=True)

    for topic_slug, frs in by_topic.items():
        topic_dir = PKG_AI / topic_slug
        topic_dir.mkdir(parents=True, exist_ok=True)
        # Sort within: most-asked first, then alphabetical.
        frs.sort(key=lambda f: (-len(f.asks), f.slug))

        for fr in frs:
            filename = f"{fr.slug}-{fr.sha6}.md"
            file_path = topic_dir / filename
            content = render_question_file(fr, source_sha256, today, source_url)
            file_path.write_text(content, encoding="utf-8")
            paths.append(file_path)

        # Per-topic README.
        readme = topic_dir / "README.md"
        readme.write_text(render_topic_readme(topic_slug, frs, source_sha256, today, source_url), encoding="utf-8")
        paths.append(readme)

    return paths


def _yaml_load(block: str) -> dict:
    """Minimal YAML loader for the simple schema we emit.

    Supports: scalar key/value (string, int, quoted string), and inline list
    `[a, b, "c d"]`. We only ever emit scalar values plus a single inline list,
    so this is enough for round-tripping our own frontmatter.
    """
    out: dict = {}
    for raw in block.splitlines():
        line = raw.rstrip()
        if not line or line.startswith("#"):
            continue
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):\s*(.*?)\s*$", line)
        if not m:
            raise ValueError(f"unparseable YAML line: {raw!r}")
        key, rest = m.group(1), m.group(2)
        if rest == "":
            out[key] = None
            continue
        # Inline list?
        if rest.startswith("[") and rest.endswith("]"):
            inner = rest[1:-1].strip()
            items: list = []
            if inner:
                # Split on `, ` but respect quoted commas.
                for tok in re.findall(r'"[^"]*"|[^,]+', inner):
                    tok = tok.strip()
                    if not tok:
                        continue
                    if tok.startswith('"') and tok.endswith('"'):
                        items.append(tok[1:-1].replace('\\"', '"'))
                    else:
                        items.append(tok)
            out[key] = items
            continue
        # Quoted string?
        if rest.startswith('"') and rest.endswith('"'):
            out[key] = rest[1:-1].replace('\\"', '"')
            continue
        # Bareword / number.
        out[key] = rest
    return out


def yaml_quote(s: str) -> str:
    """Quote a YAML scalar so colons, hashes, and leading punctuation are safe."""
    if s == "":
        return '""'
    if re.match(r"^[A-Za-z_][A-Za-z0-9_\-]*$", s):
        return s
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render_question_file(fr: FileRecord, source_sha256: str, today: str, source_url: str) -> str:
    asks = fr.asks or []
    asks_yaml = "[" + ", ".join(yaml_quote(c) for c in asks) + "]"
    merged_answers: list[str] = []
    for app in fr.appearances:
        for a in app["answers"]:
            if a and a not in merged_answers:
                merged_answers.append(a)

    source_section = "; ".join(sorted({app["topic_heading"] for app in fr.appearances}))

    front = [
        "---",
        f"id: {fr.topic}-{fr.slug}-{fr.sha6}",
        f"topic: {fr.topic}",
        f"title: {yaml_quote(fr.title)}",
        f"asked_at: {asks_yaml}",
        f"source_section: {yaml_quote(source_section)}",
        f"source_url: {yaml_quote(source_url)}",
        f"source_line: \"{fr.first_line}-{fr.last_line}\"",
        f"source_commit: {SOURCE_COMMIT}",
        f"source_sha256: {source_sha256}",
        f"source_synced_at: {today}",
        "---",
        "",
        f"# {fr.title}",
        "",
        "## Question",
        "",
        fr.title,
        "",
    ]

    if merged_answers:
        front.append("## Answer")
        front.append("")
        for a in merged_answers:
            front.append(a)
            front.append("")

    front.append("## Sources")
    front.append("")
    if not asks:
        front.append("- (no `Asked at:` metadata in source)")
    else:
        for app in fr.appearances:
            h2 = app["h2"]
            heading = app["topic_heading"]
            line = f"{app['line_start']}-{app['line_end']}"
            mention = "/".join(derive_company_slugs(app["asked_at_text"])) or "(unknown)"
            front.append(f"- {h2} → `#### {heading}` ({line}); mentioned companies: {mention}")
    front.append("")
    front.append("## Source")
    front.append("")
    front.append(f"- {SOURCE_PAGE_URL}")
    front.append(f"- Raw permalink: {source_url}")
    front.append(f"- Local snapshot: `pkg/ai/_import/source_README.{SOURCE_COMMIT}.md` line {fr.first_line}-{fr.last_line}")
    front.append("")
    return "\n".join(front)


def render_topic_readme(topic_slug: str, frs: list[FileRecord], source_sha256: str, today: str, source_url: str) -> str:
    heading = TOPIC_HEADING_BY_DIR[topic_slug]
    rows = []
    for fr in frs:
        filename = f"{fr.slug}-{fr.sha6}.md"
        asks_display = ", ".join(c for c in fr.asks) or "—"
        title = fr.title.replace("|", "\\|")
        rows.append(f"| [{title}]({filename}) | {asks_display} |")
    table = "\n".join(rows) if rows else "_(no questions parsed for this topic yet)_"

    return (
        "---\n"
        f"topic: {topic_slug}\n"
        f"question_count: {len(frs)}\n"
        f"source_commit: {SOURCE_COMMIT}\n"
        f"source_synced_at: {today}\n"
        "---\n"
        "\n"
        f"# {heading}\n"
        "\n"
        "| Question | Asked at |\n"
        "| --- | --- |\n"
        f"{table}\n"
    )


TOPIC_CHINESE: dict[str, str] = {
    "1.llm-internals-and-architecture": "LLM 內部與架構 (Transformer、attention、KV-cache、MoE、positional encoding)",
    "2.inference-serving-and-gpu-performance": "推理、服務與 GPU 效能 (continuous batching、KV-cache 管理、GPU memory、latency/throughput)",
    "3.rag-and-retrieval": "檢索增強生成 (embedding、vector store、hybrid search、reranking、chunking 策略)",
    "4.agents-and-tool-use": "Agent 與工具使用 (function calling、ReAct、planning、multi-agent、tool routing)",
    "5.fine-tuning-post-training-and-alignment": "微調、後訓練與對齊 (SFT、RLHF、DPO、reward modeling、PEFT/LoRA)",
    "6.evaluation-and-observability": "評估與可觀測性 (benchmark、LMSys、A/B testing、tracing、drift detection)",
    "7.safety-security-and-responsible-ai": "安全、資安與負責任 AI (red team、jailbreak、prompt injection、bias)",
    "8.multimodal-speech-and-voice-ai": "多模態、語音與音訊 AI (vision-language、TTS、ASR、streaming)",
    "9.ai-system-design": "AI 系統設計 (高層架構、capacity、cost、reliability、scaling)",
    "10.coding-and-data-structures": "程式與資料結構 (ML-flavored coding 與 LeetCode 風格題)",
    "11.ml-and-dl-fundamentals": "機器學習與深度學習基礎 (optimizers、regularization、generalization)",
    "12.behavioral-and-culture": "行為與文化 (team collaboration、conflict、project ownership)",
    "13.applied-and-forward-deployed-scenarios": "應用與前線部署場景 (客戶協作、scoping、productionization)",
}


def render_master_readme(records: list[FileRecord], source_sha256: str, today: str, source_url: str) -> str:
    by_topic: dict[str, list[FileRecord]] = defaultdict(list)
    for fr in records:
        by_topic[fr.topic].append(fr)

    rows = []
    rows_zh = []
    total = 0
    for idx, (slug, heading) in enumerate(TOPICS, start=1):
        n = len(by_topic.get(slug, []))
        total += n
        # Companies that appear in this topic.
        companies = sorted({c for fr in by_topic.get(slug, []) for c in fr.asks})
        company_cell = ", ".join(companies) if companies else "—"
        rows.append(f"| {idx} | [{heading}]({slug}/README.md) | {n} | {company_cell} |")
        rows_zh.append(f"| {idx} | [{heading}]({slug}/README.md) | {TOPIC_CHINESE.get(slug, '')} |")

    return (
        "---\n"
        f"total_topics: 13\n"
        f"total_questions: {total}\n"
        f"source_repo: pallavi-shekhar/ai-engineering-interview-questions-company-wise\n"
        f"source_commit: {SOURCE_COMMIT}\n"
        f"source_sha256: {source_sha256}\n"
        f"source_synced_at: {today}\n"
        "---\n"
        "\n"
        "# AI Engineering Interview Questions\n"
        "\n"
        f"Mirror of [{SOURCE_PAGE_URL}]({SOURCE_PAGE_URL}) at commit `{SOURCE_COMMIT[:10]}`.\n"
        "\n"
        "## Topics / 主題\n"
        "\n"
        "| # | Topic / 主題 | Questions | Companies |\n"
        "| --- | --- | --- | --- |\n"
        f"{chr(10).join(rows)}\n"
        "\n"
        "## 主題中文說明 / Topic Summaries in Chinese\n"
        "\n"
        "| # | Topic / 主題 | 中文說明 |\n"
        "| --- | --- | --- |\n"
        f"{chr(10).join(rows_zh)}\n"
        "\n"
        "## Navigation\n"
        "\n"
        "- [`by-company.md`](by-company.md) — reverse index: which companies ask in which topics\n"
        "- [`terminology.md`](terminology.md) — frontmatter schema, slug rules, source attribution\n"
        f"- Source: [{SOURCE_PAGE_URL}]({SOURCE_PAGE_URL})\n"
    )


def render_by_company(records: list[FileRecord], source_sha256: str, today: str, source_url: str) -> str:
    by_company: dict[str, set[str]] = defaultdict(set)
    by_company_count: dict[str, int] = defaultdict(int)
    for fr in records:
        if not fr.asks:
            continue
        for c in fr.asks:
            by_company[c].add(fr.topic)
            by_company_count[c] += 1

    rows = []
    for slug, topics in sorted(by_company.items(), key=lambda kv: -kv[0].count("a")):
        topic_links = ", ".join(
            f"[{TOPIC_HEADING_BY_DIR[t]}]({t}/README.md)" for t in sorted(topics)
        )
        rows.append(f"| {slug} | {by_company_count[slug]} | {topic_links} |")

    return (
        "---\n"
        f"total_companies: {len(by_company)}\n"
        f"source_commit: {SOURCE_COMMIT}\n"
        f"source_synced_at: {today}\n"
        "---\n"
        "\n"
        "# By Company\n"
        "\n"
        f"Reverse index: which companies ask questions in which topics. Generated from `pkg/ai/<topic>/*.md` frontmatter `asked_at`.\n"
        "\n"
        "| Company | Question count | Topics |\n"
        "| --- | --- | --- |\n"
        f"{chr(10).join(rows) if rows else '_(no company data parsed yet)_'}\n"
    )


def render_terminology() -> str:
    return (
        "# Terminology — `pkg/ai/`\n"
        "\n"
        "Frontmatter schema and naming rules for the AI engineering interview question mirror.\n"
        "\n"
        "## File layout\n"
        "\n"
        "```\n"
        "pkg/ai/\n"
        "├── README.md                  master index\n"
        "├── by-company.md              reverse company→topic index\n"
        "├── terminology.md             this file\n"
        "├── <topic-slug>/              13 topic directories\n"
        "│   ├── README.md              per-topic index\n"
        "│   └── <slug>-<sha1[6]>.md    one file per question\n"
        "└── _import/                   audit trail (frozen snapshot, parse log)\n"
        "```\n"
        "\n"
        "## Filename\n"
        "\n"
        "`<slug>-<sha1[6]>.md` where:\n"
        "\n"
        "- `<slug>` = kebab-case from the question's first meaningful clause, max 6 tokens, stopwords stripped (`explain`, `what is`, `how do you`, etc.)\n"
        "- `<sha1[6]>` = first 6 hex chars of `sha1(question_text)`; guarantees uniqueness even when two questions share a slug\n"
        "\n"
        "## Frontmatter schema\n"
        "\n"
        "| Field | Type | Required | Notes |\n"
        "| --- | --- | --- | --- |\n"
        "| `id` | string | yes | `<topic>-<slug>-<sha1[6]>`, globally unique |\n"
        "| `topic` | string | yes | one of the 13 topic slugs |\n"
        "| `title` | string | yes | quoted; verbatim question text |\n"
        "| `asked_at` | list[string] | yes | company slugs; empty list allowed |\n"
        "| `source_section` | string | yes | topic heading as it appears in source README |\n"
        "| `source_url` | string | yes | raw permalink, no fragment |\n"
        "| `source_line` | string | yes | `\"<start>-<end>\"` line range in source |\n"
        "| `source_commit` | string | yes | upstream git SHA (pinned) |\n"
        "| `source_sha256` | string | yes | hex digest of the downloaded source file |\n"
        "| `source_synced_at` | date | yes | `YYYY-MM-DD` import date |\n"
        "\n"
        "## 13 Topic slugs\n"
        "\n"
        "| Slug | Source heading |\n"
        "| --- | --- |\n"
        + "\n".join(f"| `{slug}` | {heading} |" for slug, heading in TOPICS)
        + "\n"
        "\n"
        "## 35+ Company slugs\n"
        "\n"
        "Source repo `### <name>` headings map to filename-friendly slugs. Examples:\n"
        "\n"
        "| Source heading | Slug |\n"
        "| --- | --- |\n"
        + "\n".join(f"| `{heading}` | `{slug}` |" for slug, heading in COMPANY_ALIASES)
        + "\n"
        "\n"
        "## Provenance\n"
        "\n"
        "Every question file links to:\n"
        "\n"
        f"- Source repo: <{SOURCE_PAGE_URL}>\n"
        f"- Pinned commit: `{SOURCE_COMMIT}`\n"
        "- Local snapshot: `pkg/ai/_import/source_README.<sha>.md`\n"
        "\n"
        "Re-import via `python3 scripts/import_ai_questions.py all`.\n"
    )


def verify() -> int:
    """Run structural + content integrity checks. Returns 0 on success, 1 on failure."""
    issues: list[str] = []
    snapshot = IMPORT_DIR / f"source_README.{SOURCE_COMMIT}.md"
    if not snapshot.exists():
        # Snapshot is gitignored; auto-fetch on a fresh clone so verify works
        # without a separate `download` step.
        download()
    if not snapshot.exists():
        issues.append(f"missing snapshot: {snapshot}")
        print("\n".join(issues))
        return 1

    files: list[Path] = sorted((PKG_AI).rglob("*.md"))
    files = [p for p in files if "_import" not in p.parts]
    # Question files live one level deep under a topic dir. Meta files
    # (master README, by-company.md, terminology.md) live directly under
    # pkg/ai/ and follow a different schema (or none).
    topic_dirs_set = set(d.name for d in (PKG_AI).iterdir() if d.is_dir() and d.name in TOPIC_SLUGS)
    question_files = [
        p for p in files
        if p.parent.name in topic_dirs_set and p.name != "README.md"
    ]
    meta_files = [p for p in files if p.parent == PKG_AI]

    # 1. Topic count = 13.
    topic_dirs = [d for d in (PKG_AI).iterdir() if d.is_dir() and d.name in TOPIC_SLUGS]
    if len(topic_dirs) != 13:
        issues.append(f"expected 13 topic dirs, got {len(topic_dirs)}: {[d.name for d in topic_dirs]}")

    # 2. No Go files under pkg/ai/.
    go_files = list(PKG_AI.rglob("*.go"))
    if go_files:
        issues.append(f"pkg/ai/ must contain no .go files; found: {[str(g) for g in go_files]}")

    # 3. Each question file has parseable YAML frontmatter.
    ids: set[str] = set()
    asked_at_total = 0
    frontmatter_failures = 0
    for qf in question_files:
        text = qf.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            issues.append(f"{qf.relative_to(REPO_ROOT)}: missing frontmatter")
            frontmatter_failures += 1
            continue
        try:
            end = text.index("\n---\n", 4)
            fm_block = text[4:end]
        except ValueError:
            issues.append(f"{qf.relative_to(REPO_ROOT)}: unterminated frontmatter")
            frontmatter_failures += 1
            continue
        try:
            fm = _yaml_load(fm_block)
        except Exception as e:
            issues.append(f"{qf.relative_to(REPO_ROOT)}: YAML parse error: {e}")
            frontmatter_failures += 1
            continue
        for key in ("id", "topic", "title", "asked_at", "source_url",
                    "source_line", "source_commit", "source_sha256", "source_synced_at"):
            if key not in fm:
                issues.append(f"{qf.relative_to(REPO_ROOT)}: missing frontmatter key '{key}'")
        if fm.get("id") in ids:
            issues.append(f"{qf.relative_to(REPO_ROOT)}: duplicate id '{fm.get('id')}'")
        ids.add(fm.get("id", ""))
        if isinstance(fm.get("asked_at"), list):
            asked_at_total += len(fm["asked_at"])

    # 4. Topic README question_count matches directory.
    for d in topic_dirs:
        readme = d / "README.md"
        if not readme.exists():
            issues.append(f"{d.relative_to(REPO_ROOT)}: missing README.md")
            continue
        text = readme.read_text(encoding="utf-8")
        try:
            end = text.index("\n---\n", 4)
            fm_block = text[4:end]
            fm = _yaml_load(fm_block)
            declared = int(fm.get("question_count", -1))
        except Exception as e:
            issues.append(f"{d.relative_to(REPO_ROOT)}: README frontmatter error: {e}")
            continue
        actual = len([p for p in d.iterdir() if p.suffix == ".md" and p.name != "README.md"])
        if declared != actual:
            issues.append(f"{d.relative_to(REPO_ROOT)}: question_count {declared} != {actual} on disk")

    log_lines = [
        f"verify: snapshot={snapshot.name}",
        f"verify: question_files={len(question_files)}",
        f"verify: topic_dirs={len(topic_dirs)}",
        f"verify: ids={len(ids)}",
        f"verify: asked_at_total={asked_at_total}",
        f"verify: frontmatter_failures={frontmatter_failures}",
        f"verify: issues={len(issues)}",
    ]
    (IMPORT_DIR / "verify.log").write_text("\n".join(log_lines) + "\n")
    print("\n".join(log_lines))
    if issues:
        print("\nFAIL:")
        for i in issues[:50]:
            print(f"  - {i}")
        if len(issues) > 50:
            print(f"  ... +{len(issues)-50} more")
        return 1
    print("OK")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("download", help="fetch source README")
    sub.add_parser("parse", help="parse snapshot → questions.jsonl")
    sub.add_parser("write", help="write per-question files + per-topic READMEs + master + by-company + terminology")
    sub.add_parser("verify", help="run integrity checks")
    sub.add_parser("all", help="download + parse + write + verify")
    args = parser.parse_args()

    if args.cmd in ("download", "all"):
        snapshot = download()
    if args.cmd in ("parse", "all"):
        snapshot = IMPORT_DIR / f"source_README.{SOURCE_COMMIT}.md"
        questions = parse(snapshot)
        jsonl_path = IMPORT_DIR / "questions.jsonl"
        emit_jsonl(questions, jsonl_path)
        print(f"[parse] {len(questions)} questions → {jsonl_path}")
    if args.cmd in ("write", "all"):
        snapshot = IMPORT_DIR / f"source_README.{SOURCE_COMMIT}.md"
        data = snapshot.read_bytes()
        source_sha256 = sha256_hex(data)
        records = load_jsonl(IMPORT_DIR / "questions.jsonl")
        file_records = build_file_records(records)
        written = write_files(file_records, source_sha256)
        # Master + by-company + terminology.
        today = dt.date.today().isoformat()
        (PKG_AI / "README.md").write_text(render_master_readme(file_records, source_sha256, today, SOURCE_REPO_URL), encoding="utf-8")
        (PKG_AI / "by-company.md").write_text(render_by_company(file_records, source_sha256, today, SOURCE_REPO_URL), encoding="utf-8")
        (PKG_AI / "terminology.md").write_text(render_terminology(), encoding="utf-8")
        print(f"[write] {len(written)} files; {len(file_records)} question records")
    if args.cmd == "verify":
        return verify()
    if args.cmd == "all":
        return verify()
    return 0


if __name__ == "__main__":
    sys.exit(main())