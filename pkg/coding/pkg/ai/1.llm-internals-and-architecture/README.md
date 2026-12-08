---
topic: 1.llm-internals-and-architecture
question_count: 50
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_synced_at: 2026-09-20
---

# LLM Internals and Architecture

| Question | Asked at |
| --- | --- |
| [What is the KV cache, and what are its memory implications at scale? Derive the formula.](kv-cache-memory-implications-at-scale-3bebc9.md) | openai, xai, mistral, amazon-aws, apple, nvidia, together-ai, character-ai |
| [What is a mixture-of-experts architecture and how does it scale capacity without scaling FLOPs?](mixture-experts-architecture-scale-capacity-without-80b035.md) | mistral, cohere, deepseek, moonshot-kimi, zhipu-glm, alibaba-qwen |
| [How does Byte Pair Encoding work, and what are its failure modes (numbers, code, non-Latin scripts)?](byte-pair-encoding-work-failure-modes-4a3637.md) | alibaba-qwen, sarvam, hugging-face |
| [Explain RoPE and how position interpolation / YaRN extend context beyond the trained length.](rope-position-interpolation-yarn-extend-context-9b97b0.md) | meta, moonshot-kimi, alibaba-qwen |
| [Explain the difference between pre-training, supervised fine-tuning and preference optimisation.](difference-pre-training-supervised-fine-tuning-6f96fd.md) | meta, scale-ai |
| [Compare greedy, beam search, top-k, top-p and temperature sampling. When does each fail?](greedy-beam-search-top-top-temperature-f39361.md) | apple, perplexity |
| [What is Multi-head Latent Attention (MLA) and why did DeepSeek introduce it?](multi-head-latent-attention-mla-did-db8bcb.md) | deepseek, moonshot-kimi |
| [What are Multi-Query Attention (MQA) and Grouped-Query Attention (GQA), and what do they trade away?](multi-query-attention-mqa-grouped-query-7059e9.md) | meta, mistral |
| [Walk me through what actually happens when someone calls AutoModelForCausalLM.from_pretrained(…, device_map=“auto”, torch_dtype=“auto”).](actually-happens-someone-calls-automodelforcausallm-from-8aa391.md) | hugging-face |
| [Explain the architectural choices in a Llama-class model: why grouped-query attention, RoPE and SwiGLU instead of the vanilla 2017 Transformer?](architectural-choices-llama-class-model-grouped-ab16a4.md) | meta |
| [Explain attention-free transformer architectures and their trade-offs.](attention-free-transformer-architectures-their-trade-f4c37a.md) | anthropic |
| [Compare BPE, WordPiece and Unigram tokenization. Why is `tokenizers` written in Rust, and what tokenizer bugs bite people in practice?](bpe-wordpiece-unigram-tokenization-tokenizers-written-3824d2.md) | hugging-face |
| [What breaks when you scale LLM training from 8 GPUs to thousands, and how do modern stacks deal with it?](breaks-scale-llm-training-from-gpus-4ff9ef.md) | meta |
| [What do the Chinchilla scaling laws say, and how do they differ from earlier scaling intuitions?](chinchilla-scaling-laws-say-they-differ-7c0363.md) | anthropic |
| [A conversation runs past the context window. What do you keep, and how do you decide?](conversation-runs-past-context-window-keep-cfed28.md) | character-ai |
| [DeepSeek-V3 uses auxiliary-loss-free load balancing. What was wrong with the auxiliary loss, and how does the bias trick work?](deepseek-v3-uses-auxiliary-loss-free-1085d8.md) | deepseek |
| [Walk me through DeepSeekMoE. How is it different from a standard top-2 MoE like Mixtral?](deepseekmoe-different-from-standard-top-moe-79ee3f.md) | deepseek |
| [Why did transformers displace RNNs for language modelling, and what exactly does the KV cache buy you at inference time?](did-transformers-displace-rnns-language-modelling-a464da.md) | amazon-aws |
| [What is the effect of adjusting an LLM's context window size?](effect-adjusting-llm-context-window-size-d66b38.md) | openai |
| [Explain FlashAttention. It does not reduce FLOPs, so why is it faster?](flashattention-not-reduce-flops-so-faster-ded952.md) | together-ai |
| [GLM has been bilingual Chinese/English since GLM-130B. What changes in tokenization, data and evaluation when a model must serve both languages well?](glm-has-been-bilingual-chinese-english-91a909.md) | zhipu-glm |
| [GLM-4.5 is an MoE with 355B total but 32B active parameters. Explain the economics: what does that split buy you and what does it cost?](glm-moe-with-355b-total-but-0c98d2.md) | zhipu-glm |
| [GLM's original pre-training objective is autoregressive blank infilling. How does it differ from BERT and GPT, and why did the team argue it unifies understanding and generation?](glm-original-pre-training-objective-autoregressive-92eff6.md) | zhipu-glm |
| [Walk me through what happens, tensor by tensor, in one forward pass of a decoder-only transformer.](happens-tensor-by-tensor-one-forward-622b94.md) | anthropic |
| [What are the key components of a Transformer model and why does each matter?](key-components-transformer-model-each-matter-ba6769.md) | anthropic |
| [Kimi's headline feature is very long context. When you push from 8K to hundreds of thousands of tokens, what actually breaks first, and why?](kimi-headline-feature-very-long-context-fc112e.md) | moonshot-kimi |
| [Kimi K2 is a 1T-parameter MoE with ~32B active per token and hundreds of experts. Explain the routing and the systems cost of training it.](kimi-k2-1t-parameter-moe-with-409d10.md) | moonshot-kimi |
| [Kimi K2 uses Multi-head Latent Attention (MLA). Explain what it does and how it compares to GQA for KV-cache reduction.](kimi-k2-uses-multi-head-latent-f910d2.md) | moonshot-kimi |
| [What is the lost-in-the-middle problem in long contexts and how do you address it?](lost-middle-problem-long-contexts-address-32e5b7.md) | moonshot-kimi |
| [Walk me through matrix manipulations relevant to LLM architectures.](matrix-manipulations-relevant-llm-architectures-2f3e24.md) | anthropic |
| [Mistral 7B shipped with grouped-query attention and sliding-window attention. What does each buy you, and what does each cost?](mistral-7b-shipped-with-grouped-query-f901f3.md) | mistral |
| [Explain how a Mixtral-style sparse mixture-of-experts model works. Why does a ~47B-parameter model run at roughly the cost of a ~13B one?](mixtral-style-sparse-mixture-experts-model-a6c10e.md) | mistral |
| [What is Multi-Token Prediction (MTP), why add an MTP layer, and how does it help at inference time?](multi-token-prediction-mtp-add-mtp-2fb729.md) | zhipu-glm |
| [What is multi-token prediction (MTP) and why train with it?](multi-token-prediction-mtp-train-with-93d4d2.md) | deepseek |
| [Our flagship is a sparse MoE with ~10x more total than active parameters. Why is that architecture a good fit for private enterprise deployment, and where does it hurt?](our-flagship-sparse-moe-with-10x-491699.md) | cohere |
| [What problem do chat templates solve, and what goes wrong when they're ignored?](problem-chat-templates-solve-goes-wrong-afa3bd.md) | hugging-face |
| [Qwen ships both dense and MoE models (30B with ~3B active; 235B with ~22B active). When would you pick the 30B-A3B MoE over a 32B dense?](qwen-ships-both-dense-moe-models-620a93.md) | alibaba-qwen |
| [Qwen uses byte-level BPE with a ~151K vocabulary, augmented for multilingual coverage and with digits split into single characters. Why those choices, and what are the trade-offs?](qwen-uses-byte-level-bpe-with-7ef9d3.md) | alibaba-qwen |
| [Qwen2.5 extends context to 128K (and ~1M for Turbo) using YaRN plus Dual Chunk Attention, mostly training-free. Explain how, and why post-hoc extension is attractive.](qwen2-extends-context-128k-1m-turbo-490c96.md) | alibaba-qwen |
| [Qwen3 unifies a thinking mode and a non-thinking mode in one model with a caller-settable thinking budget. How would you train that, and how would you serve it?](qwen3-unifies-thinking-mode-non-thinking-46e97f.md) | alibaba-qwen |
| [What is the relationship between cross-entropy, KL divergence and perplexity, and why is cross-entropy the training loss for language models?](relationship-cross-entropy-kl-divergence-perplexity-8fe4eb.md) | openai |
| [Explain self-attention. What is its computational complexity, and what are your options when contexts get long?](self-attention-computational-complexity-options-contexts-d1c529.md) | openai |
| [Explain SwiGLU and why gated activations replaced ReLU/GELU in modern LLM MLP blocks.](swiglu-gated-activations-replaced-relu-gelu-f90a38.md) | meta |
| [How do you take a model trained at 8K–32K and make it work at 128K or more?](take-model-trained-at-8k-32k-e14f97.md) | moonshot-kimi |
| [Why is tokenization the first bottleneck for Indian-language LLMs, and how does a low-fertility tokenizer change the economics?](tokenization-first-bottleneck-indian-language-llms-fc87a7.md) | sarvam |
| [Implement a top-k MoE router in PyTorch. Then contrast auxiliary-loss load balancing with a loss-free approach.](top-moe-router-pytorch-then-contrast-e70592.md) | zhipu-glm |
| [Implement top-k MoE routing with a shared expert in PyTorch, and point out the efficiency and correctness traps.](top-moe-routing-with-shared-expert-0e891f.md) | deepseek |
| [Why is LayerNorm placed pre-block in modern transformers, and what is RMSNorm?](layernorm-placed-pre-block-modern-transformers-0167fa.md) | — |
| [What is positional encoding in transformers, and how has it evolved (sinusoidal → learned → RoPE → ALiBi)?](positional-encoding-transformers-has-evolved-sinusoidal-ec1288.md) | — |
| [Explain scaled dot-product attention and why the 1/sqrt(d_k) scaling factor matters.](scaled-dot-product-attention-sqrt-scaling-11c55e.md) | — |
