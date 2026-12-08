---
id: 1.llm-internals-and-architecture-qwen-uses-byte-level-bpe-with-7ef9d3
topic: 1.llm-internals-and-architecture
title: "Qwen uses byte-level BPE with a ~151K vocabulary, augmented for multilingual coverage and with digits split into single characters. Why those choices, and what are the trade-offs?"
asked_at: [alibaba-qwen]
source_section: "LLM Internals and Architecture"
source_url: "https://raw.githubusercontent.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise/14c0106e2794bd4d355e6a9145b375a19b912bac/README.md"
source_line: "971-972"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: 9fb83ee5872eaaf1fd76a749bccb22a64ed2e07a7ee828b5dedb8ba00fdb5f32
source_synced_at: 2026-09-20
---

# Qwen uses byte-level BPE with a ~151K vocabulary, augmented for multilingual coverage and with digits split into single characters. Why those choices, and what are the trade-offs?

## Question

Qwen uses byte-level BPE with a ~151K vocabulary, augmented for multilingual coverage and with digits split into single characters. Why those choices, and what are the trade-offs?

## Answer

[Byte Pair Encoding](https://outcomeschool.com/blog/bpe-in-llms)

## Sources

- Frontier AI Labs → `#### LLM Internals and Architecture` (971-972); mentioned companies: alibaba-qwen

## Source

- https://github.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise
- Raw permalink: https://raw.githubusercontent.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise/14c0106e2794bd4d355e6a9145b375a19b912bac/README.md
- Local snapshot: `pkg/ai/_import/source_README.14c0106e2794bd4d355e6a9145b375a19b912bac.md` line 971-972
