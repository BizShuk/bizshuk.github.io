---
id: 1.llm-internals-and-architecture-qwen2-extends-context-128k-1m-turbo-490c96
topic: 1.llm-internals-and-architecture
title: "Qwen2.5 extends context to 128K (and ~1M for Turbo) using YaRN plus Dual Chunk Attention, mostly training-free. Explain how, and why post-hoc extension is attractive."
asked_at: [alibaba-qwen]
source_section: "LLM Internals and Architecture"
source_url: "https://raw.githubusercontent.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise/14c0106e2794bd4d355e6a9145b375a19b912bac/README.md"
source_line: "977-978"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: 9fb83ee5872eaaf1fd76a749bccb22a64ed2e07a7ee828b5dedb8ba00fdb5f32
source_synced_at: 2026-09-20
---

# Qwen2.5 extends context to 128K (and ~1M for Turbo) using YaRN plus Dual Chunk Attention, mostly training-free. Explain how, and why post-hoc extension is attractive.

## Question

Qwen2.5 extends context to 128K (and ~1M for Turbo) using YaRN plus Dual Chunk Attention, mostly training-free. Explain how, and why post-hoc extension is attractive.

## Answer

[Math Behind RoPE (Rotary Position Embedding)](https://outcomeschool.com/blog/math-behind-rope-rotary-position-embedding)

## Sources

- Frontier AI Labs → `#### LLM Internals and Architecture` (977-978); mentioned companies: alibaba-qwen

## Source

- https://github.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise
- Raw permalink: https://raw.githubusercontent.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise/14c0106e2794bd4d355e6a9145b375a19b912bac/README.md
- Local snapshot: `pkg/ai/_import/source_README.14c0106e2794bd4d355e6a9145b375a19b912bac.md` line 977-978
