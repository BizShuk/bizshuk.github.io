# Terminology — `pkg/ai/`

Frontmatter schema and naming rules for the AI engineering interview question mirror.

## File layout

```
pkg/ai/
├── README.md                  master index
├── by-company.md              reverse company→topic index
├── terminology.md             this file
├── <topic-slug>/              13 topic directories
│   ├── README.md              per-topic index
│   └── <slug>-<sha1[6]>.md    one file per question
└── _import/                   audit trail (frozen snapshot, parse log)
```

## Filename

`<slug>-<sha1[6]>.md` where:

- `<slug>` = kebab-case from the question's first meaningful clause, max 6 tokens, stopwords stripped (`explain`, `what is`, `how do you`, etc.)
- `<sha1[6]>` = first 6 hex chars of `sha1(question_text)`; guarantees uniqueness even when two questions share a slug

## Frontmatter schema

| Field | Type | Required | Notes |
| --- | --- | --- | --- |
| `id` | string | yes | `<topic>-<slug>-<sha1[6]>`, globally unique |
| `topic` | string | yes | one of the 13 topic slugs |
| `title` | string | yes | quoted; verbatim question text |
| `asked_at` | list[string] | yes | company slugs; empty list allowed |
| `source_section` | string | yes | topic heading as it appears in source README |
| `source_url` | string | yes | raw permalink, no fragment |
| `source_line` | string | yes | `"<start>-<end>"` line range in source |
| `source_commit` | string | yes | upstream git SHA (pinned) |
| `source_sha256` | string | yes | hex digest of the downloaded source file |
| `source_synced_at` | date | yes | `YYYY-MM-DD` import date |

## 13 Topic slugs

| Slug | Source heading |
| --- | --- |
| `1.llm-internals-and-architecture` | LLM Internals and Architecture |
| `2.inference-serving-and-gpu-performance` | Inference, Serving and GPU Performance |
| `3.rag-and-retrieval` | RAG and Retrieval |
| `4.agents-and-tool-use` | Agents and Tool Use |
| `5.fine-tuning-post-training-and-alignment` | Fine-Tuning, Post-Training and Alignment |
| `6.evaluation-and-observability` | Evaluation and Observability |
| `7.safety-security-and-responsible-ai` | Safety, Security and Responsible AI |
| `8.multimodal-speech-and-voice-ai` | Multimodal, Speech and Voice AI |
| `9.ai-system-design` | AI System Design |
| `10.coding-and-data-structures` | Coding and Data Structures |
| `11.ml-and-dl-fundamentals` | ML and DL Fundamentals |
| `12.behavioral-and-culture` | Behavioral and Culture |
| `13.applied-and-forward-deployed-scenarios` | Applied and Forward-Deployed Scenarios |

## 35+ Company slugs

Source repo `### <name>` headings map to filename-friendly slugs. Examples:

| Source heading | Slug |
| --- | --- |
| `Anthropic` | `anthropic` |
| `OpenAI` | `openai` |
| `Google DeepMind and Google AI` | `google-deepmind` |
| `Meta (Superintelligence Labs, FAIR, Llama)` | `meta` |
| `xAI` | `xai` |
| `Mistral AI` | `mistral` |
| `Cohere` | `cohere` |
| `DeepSeek` | `deepseek` |
| `Moonshot AI (Kimi)` | `moonshot-kimi` |
| `Zhipu AI (GLM)` | `zhipu-glm` |
| `Alibaba (Qwen)` | `alibaba-qwen` |
| `Sarvam AI` | `sarvam` |
| `Microsoft` | `microsoft` |
| `Amazon (AWS)` | `amazon-aws` |
| `Apple` | `apple` |
| `NVIDIA` | `nvidia` |
| `Tesla` | `tesla` |
| `Consumer-Scale ML Companies (Uber, Netflix, LinkedIn, Airbnb, Pinterest, Spotify)` | `consumer-ml` |
| `Databricks` | `databricks` |
| `Groq` | `groq` |
| `Together AI` | `together-ai` |
| `Hugging Face` | `hugging-face` |
| `Scale AI` | `scale-ai` |
| `Perplexity` | `perplexity` |
| `Cursor (Anysphere)` | `cursor` |
| `Cognition (Devin, Windsurf)` | `cognition` |
| `Sierra` | `sierra` |
| `Harvey` | `harvey` |
| `Glean` | `glean` |
| `Character.AI` | `character-ai` |
| `ElevenLabs` | `elevenlabs` |
| `Abridge` | `abridge` |
| `Figure AI` | `figure-ai` |
| `Waymo` | `waymo` |
| `Palantir` | `palantir` |

## Provenance

Every question file links to:

- Source repo: <https://github.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise>
- Pinned commit: `14c0106e2794bd4d355e6a9145b375a19b912bac`
- Local snapshot: `pkg/ai/_import/source_README.<sha>.md`

Re-import via `python3 scripts/import_ai_questions.py all`.
