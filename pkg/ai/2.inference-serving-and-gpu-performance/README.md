---
topic: 2.inference-serving-and-gpu-performance
question_count: 56
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_synced_at: 2026-09-20
---

# Inference, Serving and GPU Performance

| Question | Asked at |
| --- | --- |
| [What is continuous (in-flight) batching and why did it replace static batching?](continuous-flight-batching-did-replace-static-b615a9.md) | anthropic, xai, mistral, nvidia, together-ai |
| [Compare FP16, BF16, FP8, INT8, INT4 and FP4 for serving. What breaks at each step down?](fp16-bf16-fp8-int8-int4-fp4-1e0d97.md) | mistral, apple, nvidia, together-ai, character-ai |
| [How would you cut LLM serving cost by 10x? Enumerate every lever and rank them.](cut-llm-serving-cost-by-10x-c13caf.md) | microsoft, amazon-aws, nvidia, cursor |
| [Your p99 latency doubled after a deploy with no model change. Walk through the diagnosis.](p99-latency-doubled-after-deploy-with-bb175c.md) | openai, amazon-aws, databricks, perplexity |
| [Explain the prefill and decode phases. Why is prefill compute-bound and decode memory-bandwidth-bound?](prefill-decode-phases-prefill-compute-bound-5c2d8f.md) | moonshot-kimi, nvidia, together-ai |
| [Compare tensor, pipeline, data, sequence and expert parallelism. When do you combine them?](tensor-pipeline-data-sequence-expert-parallelism-3b7832.md) | meta, amazon-aws, nvidia |
| [What are TTFT, TPOT, ITL and throughput, and how do they trade against each other?](ttft-tpot-itl-throughput-they-trade-342912.md) | microsoft, apple, perplexity |
| [When would you choose vLLM vs SGLang vs TensorRT-LLM vs a custom stack?](choose-vllm-vs-sglang-vs-tensorrt-19ca01.md) | nvidia, together-ai |
| [Explain disaggregated prefill/decode serving and when it pays for itself.](disaggregated-prefill-decode-serving-pays-itself-729d9e.md) | moonshot-kimi, groq |
| [How does PagedAttention work, and what problem of KV-cache fragmentation does it solve?](pagedattention-work-problem-kv-cache-fragmentation-01ec1c.md) | nvidia, together-ai |
| [Explain prefix caching / prompt caching. When should you use it, and what invalidates a cached prefix?](prefix-caching-prompt-caching-use-invalidates-ee3863.md) | moonshot-kimi, character-ai |
| [Do the roofline maths: how many tokens/sec can one H100 produce for a 70B model at batch size 1?](roofline-maths-many-tokens-sec-can-203cd3.md) | nvidia, together-ai |
| [What is speculative decoding? Why is output quality preserved, and when does it not help?](speculative-decoding-output-quality-preserved-not-c9bde3.md) | nvidia, together-ai |
| [A 70B dense model at 8-bit weights, chips with ~230 MB of SRAM each. Walk me through the deployment and the unit economics.](70b-dense-model-at-bit-weights-2fc6ef.md) | groq |
| [Design a batched inference system where 100 requests take the same time as 1.](batched-inference-system-where-100-requests-2d4605.md) | anthropic |
| [Budget the compute and latency for the onboard stack. What breaks when a model gets bigger?](budget-compute-latency-onboard-stack-breaks-7a6f29.md) | waymo |
| [A chat assistant re-sends a long conversation history on every turn. How do you avoid recomputing all of it, and what are the pitfalls?](chat-assistant-re-sends-long-conversation-7b8888.md) | moonshot-kimi |
| [A colleague wants to move the semantic layer to the cloud so you can use a much bigger model. Walk me through the latency budget.](colleague-wants-move-semantic-layer-cloud-52b086.md) | figure-ai |
| [A Copilot chat feature has a p95 budget of 3 seconds to first useful content. Where does the time go, and how do you cut it?](copilot-chat-feature-has-p95-budget-bcc3cd.md) | microsoft |
| [A customer's Bedrock-hosted workload costs too much. Cut inference cost dramatically without unacceptable quality loss.](customer-bedrock-hosted-workload-costs-too-592eae.md) | amazon-aws |
| [How do you deploy a capable assistant on cost-sensitive or on-device hardware without a datacentre GPU? Walk through the efficiency toolkit.](deploy-capable-assistant-on-cost-sensitive-45c6b7.md) | sarvam |
| [Determinism is the headline claim. What does it actually buy at p99, and why does it matter especially for agentic workloads?](determinism-headline-claim-actually-buy-at-38eca7.md) | groq |
| [Dialogues here average around 180 messages. Design the cache that sits between turns.](dialogues-here-average-around-180-messages-811f2d.md) | character-ai |
| [Walk me through why you would disaggregate prefill and decode onto separate machines, as Mooncake does. What does that buy you and what does it cost?](disaggregate-prefill-decode-onto-separate-machines-7d82ad.md) | moonshot-kimi |
| [Estimate the annual serving cost of adding an LLM summary feature for 100 million weekly active users, and how you'd cut it by 10x.](estimate-annual-serving-cost-adding-llm-2ed313.md) | microsoft |
| [Estimate the GPU memory needed to serve a 70B model: weights, KV cache, activations, fragmentation.](estimate-gpu-memory-needed-serve-70b-35ce29.md) | nvidia |
| [Estimate the KV-cache memory for a 3B on-device model at 4k context, and name the levers that shrink it.](estimate-kv-cache-memory-3b-on-c4da17.md) | apple |
| [Estimate the KV-cache memory to serve a 70B-class model at 128k context. What do you do when it doesn't fit?](estimate-kv-cache-memory-serve-70b-aa7262.md) | xai |
| [Estimate the KV-cache memory for serving Mistral 7B, and design the rolling-buffer cache that sliding-window attention enables.](estimate-kv-cache-memory-serving-mistral-b7745e.md) | mistral |
| [Estimate what one message costs us to serve, and tell me which lever moves it most.](estimate-one-message-costs-serve-which-adbd45.md) | character-ai |
| [Walk me through the latency budget of a query: query understanding → retrieval → rerank → LLM answer. Where do you spend and where do you cut?](latency-budget-query-query-understanding-retrieval-550006.md) | glean |
| [An LPU has no HBM at all, just on-die SRAM. Redo the decode roofline argument for that machine and tell me what changes.](lpu-has-no-hbm-at-all-93d8a9.md) | groq |
| [You need to quantize a model for a customer's hardware. How do you choose a scheme, and how do you prove quality hasn't regressed?](need-quantize-model-customer-hardware-choose-134407.md) | mistral |
| [You need to run a ~3B-parameter language model on a phone with tight memory and power budgets. What changes versus serving the same model in a datacenter?](need-run-3b-parameter-language-model-17279c.md) | apple |
| [You need to serve a Llama-class 70B+ model to hundreds of millions of assistant users. What does the serving stack look like and where does the money go?](need-serve-llama-class-70b-model-7ed9fb.md) | meta |
| [The note should be ready before the clinician leaves the room. Build me the latency budget, and tell me where the money goes.](note-be-ready-before-clinician-leaves-57eb7d.md) | abridge |
| [On a GPU you batch to amortise weight reads. What is the batching calculus on an SRAM-only machine, and how should that change how we price?](on-gpu-batch-amortise-weight-reads-14640a.md) | groq |
| [The onboard compute budget is fixed. Walk me through quantizing and pruning a vision model without losing recall on small objects.](onboard-compute-budget-fixed-quantizing-pruning-015ef1.md) | tesla |
| [Our serving cost is dominated by KV cache, not weights. Get it down by an order of magnitude and tell me what you give up.](our-serving-cost-dominated-by-kv-15bfab.md) | character-ai |
| [p95 time-to-first-token regressed from 1.2 s to 3 s after a release. Walk me through finding and fixing it.](p95-time-first-token-regressed-from-aff8e5.md) | perplexity |
| [Design the parallelism strategy for serving a 405B-parameter dense model. TP, PP, EP: what goes where and why?](parallelism-strategy-serving-405b-parameter-dense-a80711.md) | nvidia |
| [Explain post-training quantization versus quantization-aware training. What breaks when you push weights to 2–4 bits, and how do you recover quality?](post-training-quantization-versus-quantization-aware-eb875b.md) | apple |
| [Price a dedicated endpoint: estimate cost per million output tokens for a 70B model, and explain the throughput-latency trade.](price-dedicated-endpoint-estimate-cost-per-53d5aa.md) | together-ai |
| [Design a rate limiter for an LLM API where cost scales with tokens, not requests.](rate-limiter-llm-api-where-cost-503d5b.md) | xai |
| [Design the scheduler for a continuous-batching inference engine.](scheduler-continuous-batching-inference-engine-274327.md) | together-ai |
| [How would you serve a large mixture-of-experts model on a statically scheduled fabric when expert selection is data-dependent?](serve-large-mixture-experts-model-on-376fd3.md) | groq |
| [Serving a custom completion model to millions of DAU: walk me through the inference-cost model and your top three levers.](serving-custom-completion-model-millions-dau-f0e470.md) | cursor |
| [Serving real-time TTS is a different capacity problem from serving a text LLM. Why, and how do you plan capacity?](serving-real-time-tts-different-capacity-dfd6ed.md) | elevenlabs |
| [Design the serving stack for a Claude-scale LLM API. Maximise GPU utilisation without wrecking p99 latency.](serving-stack-claude-scale-llm-api-066e93.md) | anthropic |
| [Sketch how you would serve a 671B-parameter MoE model with low latency under GPU-memory constraints.](sketch-serve-671b-parameter-moe-model-24e72e.md) | deepseek |
| [Explain speculative decoding. When does it help, when does it hurt, and why adapt the speculator to live traffic?](speculative-decoding-help-hurt-adapt-speculator-807bf8.md) | together-ai |
| [What does TensorRT / TensorRT-LLM actually do to a model to make it faster, and when will it not help?](tensorrt-tensorrt-llm-actually-model-make-a90394.md) | nvidia |
| [Time-to-first-token for your on-device feature is 1.8 s. Walk me through diagnosing and fixing it.](time-first-token-on-device-feature-63d449.md) | apple |
| [You train natively in int8 rather than doing post-training quantization. Defend that.](train-natively-int8-rather-than-doing-3f14cc.md) | character-ai |
| [You want to serve a 70B-parameter model on a single 80 GB GPU. Walk me through whether it fits and what single-stream tokens/sec you'd expect.](want-serve-70b-parameter-model-on-bcc1e4.md) | nvidia |
| [What is chunked prefill, and why does it improve tail latency under mixed traffic?](chunked-prefill-improve-tail-latency-under-8e9627.md) | — |
