---
id: 9.ai-system-design-pair-lpx-decode-accelerators-with-nvidia-78635e
topic: 9.ai-system-design
title: "We pair LPX decode accelerators with NVIDIA GPUs doing prefill and attention. Design the serving path across those two machines."
asked_at: [groq]
source_section: "AI System Design"
source_url: "https://raw.githubusercontent.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise/14c0106e2794bd4d355e6a9145b375a19b912bac/README.md"
source_line: "1392-1393"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: 9fb83ee5872eaaf1fd76a749bccb22a64ed2e07a7ee828b5dedb8ba00fdb5f32
source_synced_at: 2026-09-20
---

# We pair LPX decode accelerators with NVIDIA GPUs doing prefill and attention. Design the serving path across those two machines.

## Question

We pair LPX decode accelerators with NVIDIA GPUs doing prefill and attention. Design the serving path across those two machines.

## Answer

[Prefill-Decode Disaggregation in LLM Inference](https://outcomeschool.com/blog/prefill-decode-disaggregation) and [How does an LPU work?](https://outcomeschool.com/blog/how-does-an-lpu-work)

## Sources

- AI Infrastructure and Platform Companies → `#### AI System Design` (1392-1393); mentioned companies: groq

## Source

- https://github.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise
- Raw permalink: https://raw.githubusercontent.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise/14c0106e2794bd4d355e6a9145b375a19b912bac/README.md
- Local snapshot: `pkg/ai/_import/source_README.14c0106e2794bd4d355e6a9145b375a19b912bac.md` line 1392-1393
