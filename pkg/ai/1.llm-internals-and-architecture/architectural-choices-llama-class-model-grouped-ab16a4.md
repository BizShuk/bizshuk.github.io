---
id: 1.llm-internals-and-architecture-architectural-choices-llama-class-model-grouped-ab16a4
topic: 1.llm-internals-and-architecture
title: "Explain the architectural choices in a Llama-class model: why grouped-query attention, RoPE and SwiGLU instead of the vanilla 2017 Transformer?"
asked_at: [meta]
source_section: "LLM Internals and Architecture"
source_url: "https://raw.githubusercontent.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise/14c0106e2794bd4d355e6a9145b375a19b912bac/README.md"
source_line: "676-677"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: 9fb83ee5872eaaf1fd76a749bccb22a64ed2e07a7ee828b5dedb8ba00fdb5f32
source_synced_at: 2026-09-20
---

# Explain the architectural choices in a Llama-class model: why grouped-query attention, RoPE and SwiGLU instead of the vanilla 2017 Transformer?

## Question

Explain the architectural choices in a Llama-class model: why grouped-query attention, RoPE and SwiGLU instead of the vanilla 2017 Transformer?

## Answer

[Grouped Query Attention](https://outcomeschool.com/blog/grouped-query-attention), [Math Behind RoPE (Rotary Position Embedding)](https://outcomeschool.com/blog/math-behind-rope-rotary-position-embedding) and [Feed-Forward Networks in LLMs](https://outcomeschool.com/blog/feed-forward-networks-in-llms)

## Sources

- Frontier AI Labs → `#### LLM Internals and Architecture` (676-677); mentioned companies: meta

## Source

- https://github.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise
- Raw permalink: https://raw.githubusercontent.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise/14c0106e2794bd4d355e6a9145b375a19b912bac/README.md
- Local snapshot: `pkg/ai/_import/source_README.14c0106e2794bd4d355e6a9145b375a19b912bac.md` line 676-677
