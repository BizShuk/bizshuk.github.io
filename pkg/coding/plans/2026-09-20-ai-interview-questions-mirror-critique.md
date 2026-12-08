# Critique of `2026-09-20-ai-interview-questions-mirror.md` (AI Qs Mirror Plan)

Stress-test of the import plan against the live source repo (`pallavi-shekhar/ai-engineering-interview-questions-company-wise`, HEAD `14c0106e2794bd4d355e6a9145b375a19b912bac`, 2,047 lines / 146 KB).

Verdict up front: the plan ships, but **four things will break** and **two more are silently wrong**. Fix list at the bottom.

---

## Verified facts (so the critique is grounded)

- Source has **one branch: `main`** at SHA `14c0106e2794bd4d355e6a9145b375a19b912bac`. No `master`. Plan's "both `main` and `master` with identical content" is wrong.
- Source has **10 common H3 topics** in the "Common Questions Asked Across Companies" section (lines 116–443).
- Source has **13 distinct topic labels** total: the 10 above plus `ML and DL Fundamentals`, `Behavioral and Culture`, and `Applied and Forward-Deployed Scenarios` — the last three appear as **H4s inside company sections**, never as H3.
- 305 question bullets confirmed via `grep -E '^- .+\?$'`. The "common" + per-company split: 10 in "Common / LLM Internals" alone, 17 in OpenAI-specific, 13 in Anthropic-specific, ~9 in "Common / Coding and Data Structures".
- The KV-cache question is asked at **8 companies** (OpenAI, xAI, Mistral, Apple, NVIDIA, Together, Amazon, Character.AI). One question → many `asked_at` entries is the common case, not the exception.
- Some questions have **Answer but no Asked at** (e.g. "Why is LayerNorm placed pre-block…"). Parser must tolerate missing `Asked at`.
- `Asked at` company names are written as Markdown link fragments, e.g. `[Meta](#meta-superintelligence-labs-fair-llama)`. Fragment is the GitHub-anchor form of the H3 heading.
- Existing project: `pkg/ai/` is empty (no `.gitkeep`). `pkg/` currently has only `ai/` and no other subdirs — so `pkg/ai/` is in fact the **first non-Go content under `pkg/`**, but the repo already has non-Go content (`docs/`, `plans/`, `README.md`, `CLAUDE.md`).
- `go test ./pkg/...` is a no-op only because there are zero `.go` files. Adding a stray `doc.go` to `pkg/ai/` later would silently start compiling it. The CLAUDE.md update must lock this down.

---

## Per-question critique

### 1. Directory layout — flat-by-topic is the right call

Flat is correct. The deep per-company mirror alternative doubles files for every shared question (KV-cache alone would be 8 copies), and breaks the user's stated primary axis (topic).

But the plan is **missing a navigational cross-cut**: there's no fast way to answer "what does Anthropic ask?" without `grep`-ing every frontmatter. Add a **generated navigation page** at `pkg/ai/by-company.md` (single file, no per-company subdir) listing each company → questions they ask. This is derived data, not content, so it doesn't duplicate and doesn't conflict with the topic-primary axis.

Verdict: keep flat-by-topic. Add `pkg/ai/by-company.md` as a derived index. Skip per-company subdirs.

### 2. Slug & dedup rule — current rule is broken; switch to one canonical file per unique question

The "-<company>" suffix rule has two fatal problems:

1. **Different questions collide on starting words.** Look at the Anthropic section: "Build core business logic for a toy banking application", "Build an in-memory database", "Create a task scheduler", "Build an OOP system…" — four distinct questions that all slug-prefix `build` or share `build-…`. The first-wins rule silently renames three of them to `<slug>-anthropic`, and because the rule's second branch says "both files carry all source companies in frontmatter," the second file becomes a duplicate of the first with a different title and a confused attribution. **This is not deduplication; it's mis-attribution with a paper trail.**
2. **Order-dependence.** Slug assignment depends on the order companies appear in the source README. Re-running the script after a source update can re-shuffle which question gets the bare slug.

**Recommended rule** (deterministic, order-independent, content-addressed):

- Canonical filename: `<slug>.md` where `<slug>` is derived from a *content fingerprint*, not from the question text alone. Concretely: take the first 3–5 *normalized tokens* of the question (lowercase, strip stopwords, drop "explain / what is / walk me through"), then append `-<sha1(question_text)[:6]>` to guarantee uniqueness even for ambiguous starts. Example: `build-a-banking-application-7f3a2c.md`.
- One file per unique question. `asked_at` is a **list** in frontmatter with every company that asks it.
- Per-topic README's "Asked at" column is computed from frontmatter (`asked_at` ∩ topic-bucket), not from filename.
- `by-company.md` is computed from frontmatter across all topics.

This kills the duplicate-file class of bugs entirely.

### 3. Frontmatter schema — keep simple, but `asked_at` MUST be a list

```yaml
---
id: <topic>-<slug>            # globally unique; drop the <topic>- prefix if <slug> is already globally unique
topic: llm-internals-and-architecture
title: "What is the KV cache, and what are its memory implications at scale? Derive the formula."
asked_at: [openai, xai, mistral-ai, amazon, apple, nvidia, together-ai, character-ai]
source_section: LLM Internals and Architecture
source_url: https://raw.githubusercontent.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise/14c0106e2794bd4d355e6a9145b375a19b912bac/README.md
source_line: 122-124
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: <sha256 of frozen snapshot>
source_synced_at: 2026-09-20
---
```

- `topic` (singular) is right — user picked it. **Don't add `tags`**. The 13-distinct-topic case (Behavioral/Culture, ML/DL Fundamentals, Applied/Forward-Deployed) is a coverage problem (#8 below), not a "multi-topic per question" problem.
- `company` MUST be a list. One-question-asked-by-N-companies is the dominant case.
- `sources: [{company, section, url}]` (plan's proposed shape) is **over-engineered** for a one-shot mirror and makes `asked_at` derivation harder (would have to flatten `sources[].company`). Flatten to `asked_at` + `source_section`.
- `url: <fragment>` is **fragile** — GitHub regenerates anchors from headings; a heading rename silently breaks every fragment URL. Use the raw permalink at the pinned commit SHA (stable) + a `source_line` field for humans.
- `source_commit` is realistic and the right call. `source_synced_at` alone is **not enough** — without SHA you can't reproduce. Add `source_sha256` of the downloaded file so local drift is detectable.
- Quotes around `title:` are mandatory — titles contain colons, dashes, question marks.

### 4. Index files — two tiers, plus a derived cross-cut

- `pkg/ai/README.md` (master): yes. Counts and topic/company tables.
- `pkg/ai/<topic>/README.md` (per-topic): yes. The "Asked at" column is computed.
- `pkg/ai/by-company.md` (single file, derived from frontmatter): yes, useful and cheap. Not a third tier of content — a navigation page.

Skip per-company subdirs and per-company README trees. They duplicate and they make per-topic indexes redundant.

### 5. Import script location — move it out of `pkg/`

`pkg/ai/_import/import_ai_questions.py` mixes content and tooling. The Go compiler will tolerate it (no `.go` files = no compile), but it's confusing: future Claude sessions opening `pkg/ai/` will see `_import/` and may not realize it's a one-shot.

Recommendation:

- Script at **`scripts/import_ai_questions.py`** (repo root, no `scripts/` dir yet — create it). Idempotent. Re-runnable.
- Audit artifacts (`source_README.md`, `questions.jsonl`) can stay under `pkg/ai/_import/` as a frozen snapshot, since they document provenance of the content next to it. Use a leading underscore so the `pkg/ai/README.md` and any future indexer can exclude them.

### 6. Source pinning — commit SHA is right, but the plan has a factual error

Plan: "The repo has both `main` and `master` branches with identical content." **Wrong.** Only `main` exists, at `14c0106e2794bd4d355e6a9145b375a19b912bac`.

`source_synced_at` alone is not enough — it's a date, not a content reference. Pin both:

- `source_commit: 14c0106e…` (for reproducibility)
- `source_sha256: <hex>` (proves the local snapshot matches the upstream snapshot at that SHA)
- `source_synced_at: 2026-09-20` (for human reference)

Add a `--verify` mode to the import script that re-downloads at the pinned SHA and checks sha256. If upstream rewrites history (force-push), the SHA pin breaks loudly rather than silently.

### 7. Verification — `wc -l` is the wrong tool

Exact-count checks will rot the day the source repo updates (the README literally says "We will keep updating this with new questions and answers"). Replace the brittle checks with **structural** checks:

1. **Frontmatter schema** — for every `pkg/ai/**/*.md`, parse YAML; assert required keys (`id`, `topic`, `title`, `asked_at`, `source_url`, `source_commit`); reject files that don't conform.
2. **Id global uniqueness** — every `id` across `pkg/ai/` is unique. Catches cross-topic collisions.
3. **Per-topic count = directory count** — `pkg/ai/<topic>/README.md`'s `question_count` equals `ls pkg/ai/<topic>/*.md ! -name README.md | wc -l`. Catches index drift.
4. **Master vs per-topic** — `pkg/ai/README.md`'s per-topic row matches each per-topic README's count. Catches index drift at the master level.
5. **`asked_at` non-empty** — every file has ≥ 1 company in `asked_at`, OR is explicitly flagged `asked_at: []` with a `coverage_note:` field (for the few "Answer-only, no Asked at" cases).
6. **Slug uniqueness within topic** — no two files in a topic share a stem. Catches dedup failures.
7. **Title ↔ H1 ↔ frontmatter** — file's H1 equals `title:` field. Catches copy-paste leftovers.
8. **Spot-check semantic** — 5 random files, eyeball against source: title correct, asked_at complete, source_line points to the right bullet.

Drop `find ... | wc -l = 305` from the verification list. Replace with "log the count; don't assert it."

### 8. What's wrong, missing, or redundant

**Missing — and the biggest hole in the plan:**

**`coding/CLAUDE.md` update.** Without it, future Claude sessions won't know `pkg/ai/` is a Markdown-only bucket, won't know there's a frontmatter schema to follow, won't know that dropping a `.go` file there is forbidden, won't know how to extend it. The plan's "mitigation" is a note inside `pkg/ai/README.md` — that's for readers, not for future agent runs. The note belongs in `CLAUDE.md`.

Concrete addition to `CLAUDE.md`:
```
## `pkg/` 慣例 (Package Convention)
- `pkg/<name>/` 預設為 Go 套件 (含 `_test.go`), 走 `go test ./pkg/<name>/...`.
- 例外: `pkg/ai/` 是純 Markdown AI 工程面試題庫, 不含 `.go`,
  frontmatter 規範見 `pkg/ai/terminology.md`. 不要在 `pkg/ai/` 放任何 `.go` 檔.
```

And update `README.md`'s module table to mention `pkg/ai/`.

**Wrong — coverage miss:**

The plan lists **10 topic folders**, but the source has **13 distinct topic labels**. Missing from the plan:

- `ml-and-dl-fundamentals/` — appears as H4 inside Anthropic, Meta, xAI, Mistral, etc.
- `behavioral-and-culture/` — appears as H4 inside every company section.
- `applied-and-forward-deployed-scenarios/` — appears as H4 inside Palantir and likely others.

If the script only knows the 10 H3 topics, questions under those three H4s get **silently dropped or mis-routed** (depending on how the parser handles H4s it doesn't recognize). Either add three folders or, if user wants strict 10-topics, drop those questions and log them as `coverage_gaps.md` for explicit review.

User said "full coverage of all 6 sections" but also "10 common topics" — the plan needs to surface this discrepancy and pick.

**Wrong — topic-folder name drift:**

The plan's folder names are mostly fine but the source uses `RAG and Retrieval` (the plan has `rag-and-retrieval/`) and `Multimodal, Speech and Voice AI` (the plan has `multimodal-speech-and-voice-ai/`). The script must lowercase + kebab-case the **H3 headings exactly**, or the topic field in frontmatter and the directory name will silently diverge. Pin a `topic_slug()` function and unit-test it against the known list of 13 H3/H4 headings.

**Wrong — parser regex misses nested topics:**

Plan regex `^#### (.+)$` for topic headings — but H4s appear *inside* company sections (e.g., `#### Behavioral and Culture` under `### Anthropic`). The parser must (a) recognize that H4 re-defines the topic scope for the next batch of bullets, and (b) not assume every bullet under a company H3 belongs to the same topic. Currently the plan's mental model is "topics are H3, companies are H3" — the source actually has H3 companies containing H4 sub-topics. Build a proper state machine, not two flat regexes.

**Wrong — companies with parenthesized names:**

`### Meta (Superintelligence Labs, FAIR, Llama)`, `### Moonshot AI (Kimi)`, `### Consumer-Scale ML Companies (Uber, Netflix, LinkedIn, Airbnb, Pinterest, Spotify)` — these need stable company slugs. Pin a slug map (`Meta (Superintelligence Labs, FAIR, Llama)` → `meta`) and use it everywhere; don't derive slugs from H3 text on the fly. Same for the `Asked at:` link text vs fragment divergence (`Google DeepMind` link text vs `google-deepmind-and-google-ai` fragment).

**Redundant — `_import/` location:**

Already covered in #5.

**Redundant — "first non-Go content bucket" framing:**

`docs/`, `plans/`, `README.md`, `CLAUDE.md` are all non-Go content already. `pkg/ai/` is the first non-Go content under `pkg/`. Reword the risk statement to be accurate.

**Missing — PR split:**

305 new files in one PR is review-hostile. Recommend:

- PR1: schema + import script + 10 sample questions + master README + CLAUDE.md update. Reviewers can validate the schema against 10 examples before bulk import.
- PR2: bulk import (295 remaining) + per-topic READMEs.
- PR3: by-company.md + audit pass + final verification.

**Missing — Go-tooling isolation:**

Currently safe only by absence of `.go` files. CLAUDE.md update must lock this. Add a CI guard (optional): `find pkg/ai -name '*.go'` returns empty.

**Missing — the question text question marks:**

`^- (.+\?)$` regex assumes every question ends with `?`. Some coding/implementation questions do ("Implement a KV cache and single-step decode.", "Build a task scheduler."). Use `^- (.+)$` and validate the title's first character/word pattern separately, or filter heuristically. Otherwise ~30 coding questions are silently dropped.

---

## Things that would break in production

1. **Plan claim of dual-branch (`main` + `master`) is false.** Source has only `main`. `source_commit` pinning works, but the plan text needs correction so future operators don't chase a phantom branch.
2. **ML/DL Fundamentals + Behavioral/Culture + Applied/Forward-Deployed questions get silently dropped** if the script only knows 10 topics. ~30–50 questions missing.
3. **Slug collision in Coding and Data Structures** — first-wins rule renames three out of four "Build X" questions to `<slug>-anthropic.md` with the wrong attribution in the `asked_at` list. Latent data corruption.
4. **Fragments in `url:` are unstable** — GitHub regenerates anchors from heading slugs; a heading rename (e.g., adding "(Kimi)" to Moonshot AI) breaks every fragment URL pointing to it. Use the raw permalink + `source_line`.
5. **Regex misses non-`?` coding questions** — `^- (.+\?)$` excludes ~30 "Implement X" / "Build Y" questions. Switch to `^- (.+)$` with content validation.
6. **`Asked at:` sometimes absent** (LayerNorm example). Parser must accept and tag these as `asked_at: []` with a `coverage_note:` so they're visible rather than dropped.
7. **H4 topic state-machine missing** — questions under company H3 with H4 sub-topic scoping will mis-attribute to the wrong topic. The two-regex mental model in the plan is wrong.
8. **YAML title with colons** — must be quoted or PyYAML round-trip corrupts it. Pick one quoting style and enforce it in the script.

---

## Recommended changes (concrete, prioritized)

**Must-fix before importing:**

1. Decide on topic count: 10 (drop 3) or 13 (add `ml-and-dl-fundamentals/`, `behavioral-and-culture/`, `applied-and-forward-deployed-scenarios/`). User call. Plan should surface this.
2. Replace slug rule with content-hashed uniqueness (drop the "-<company>" suffix entirely; one canonical file per unique question).
3. Build proper H3/H4 state machine in parser. Topics can be either H3 or H4 depending on context.
4. Fix `source_commit` claim (only `main` exists).
5. Drop `^- (.+\?)$` for `^- (.+)$` plus content validation; capture non-`?` coding questions.
6. Update `coding/CLAUDE.md` with the `pkg/ai/` Markdown-only convention before any files are written.
7. Pin a company-slug map for parenthesized names.

**Should-fix:**

8. Move import script to `scripts/import_ai_questions.py`; keep audit artifacts under `pkg/ai/_import/`.
9. Add `by-company.md` as a derived navigation page.
10. Replace `wc -l = 305` with structural verification (schema, id uniqueness, count cross-check).
11. Use raw permalink + `source_line` instead of fragment URLs.
12. Add `source_sha256` to frontmatter.

**Nice-to-have:**

13. Split into 3 PRs (schema + samples → bulk → audit).
14. Add a CI check that `find pkg/ai -name '*.go'` is empty.

---

## Critical Files for Implementation

- `/Users/shuk/projects/research/coding/plans/2026-09-20-ai-interview-questions-mirror.md` — the plan being critiqued (this file's review target)
- `/Users/shuk/projects/research/coding/CLAUDE.md` — must be updated with `pkg/ai/` convention before any import work; currently has zero mention of `pkg/ai/` or non-Go Markdown buckets
- `/Users/shuk/projects/research/coding/README.md` — modules table must list `pkg/ai/`; currently shows only `hackrank/`, `general/`, `leetcode/`
- `/Users/shuk/projects/research/coding/pkg/ai/` — empty target directory; will hold 305 question files + 10 topic READMEs + master README + terminology
- `/Users/shuk/projects/research/coding/docs/terminology.md` — existing terminology precedent; the new `pkg/ai/terminology.md` should mirror its structure (table format, bilingual headers)
