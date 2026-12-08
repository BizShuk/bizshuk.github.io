---
topic: 5.fine-tuning-post-training-and-alignment
question_count: 43
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_synced_at: 2026-09-20
---

# Fine-Tuning, Post-Training and Alignment

| Question | Asked at |
| --- | --- |
| [Prompting, RAG or fine-tuning: give me your decision framework with cost and latency attached.](prompting-rag-fine-tuning-decision-framework-b648e1.md) | openai, mistral, cohere, microsoft, databricks, glean |
| [What is RLVR (RL with verifiable rewards) and where does it beat a learned reward model?](rlvr-rl-with-verifiable-rewards-where-4a565b.md) | zhipu-glm, alibaba-qwen, sarvam, scale-ai |
| [What is DPO and why did it displace PPO-based RLHF at many labs? When is online RL still better?](dpo-did-displace-ppo-based-rlhf-a3494b.md) | hugging-face, scale-ai |
| [Do the GPU memory maths for full fine-tuning a 7B model in bf16 with Adam. Now with LoRA.](gpu-memory-maths-full-fine-tuning-fbc3e4.md) | mistral, hugging-face |
| [Compare LoRA, prefix tuning, prompt tuning and full fine-tuning. When would you choose each?](lora-prefix-tuning-prompt-tuning-full-fa9b2c.md) | sarvam, apple |
| [After fine-tuning on a customer's task, target accuracy is up but the model got worse at everything else. What happened and what do you do?](after-fine-tuning-on-customer-task-86303d.md) | mistral |
| [What is catastrophic forgetting and how do you mitigate it during fine-tuning?](catastrophic-forgetting-mitigate-during-fine-tuning-6da6f4.md) | mistral |
| [Explain Constitutional AI. What does it buy you over vanilla RLHF, and what doesn't it solve?](constitutional-ai-buy-over-vanilla-rlhf-61c599.md) | anthropic |
| [A customer's distributed training job on your GPU cluster gets 55% scaling efficiency at 64 nodes. Debug it.](customer-distributed-training-job-on-gpu-a17aa5.md) | together-ai |
| [Design a deduplication pipeline for a web-scale pretraining corpus. It has to run as a streaming process.](deduplication-pipeline-web-scale-pretraining-corpus-bd239a.md) | xai |
| [What is distillation, and how do you build a strong small model from a large one?](distillation-strong-small-model-from-large-1656cb.md) | alibaba-qwen |
| [DualPipe overlaps computation and communication in training. Why is that overlap the whole game at this scale, and what is the trade-off?](dualpipe-overlaps-computation-communication-training-overlap-1e4ede.md) | deepseek |
| [Fine-tune an 8B model on a single 24 GB GPU. Walk me through the memory maths and the exact stack you'd use.](fine-tune-8b-model-on-single-6d513e.md) | hugging-face |
| [When would you fine-tune instead of using RAG or prompt engineering, and if you do, LoRA or full fine-tuning?](fine-tune-instead-using-rag-prompt-d68fbe.md) | databricks |
| [FP8 training at 671B scale is hard. What actually breaks in low precision, and how do you make it stable?](fp8-training-at-671b-scale-hard-666c5a.md) | deepseek |
| [GLM-4.5 is a hybrid reasoning model with a thinking mode and a direct-response mode. How do you build one model that does both, and what are the training and serving implications?](glm-hybrid-reasoning-model-with-thinking-836491.md) | zhipu-glm |
| [GLM-4.5's post-training trains expert models per domain then unifies with self-distillation. Walk through why you would train specialists and then merge them.](glm-post-training-trains-expert-models-e291b1.md) | zhipu-glm |
| [Explain GRPO and why dropping the value network matters at scale.](grpo-dropping-value-network-matters-at-8a7283.md) | deepseek |
| [You have one on-device base model but a dozen features: summarization, rewriting, reply suggestions, tone adjustment. How do you specialise without shipping a dozen models?](have-one-on-device-base-model-8edaa3.md) | apple |
| [How would you improve an on-device model using signals from user devices without collecting user content?](improve-on-device-model-using-signals-482238.md) | apple |
| [Kimi K1.5 scaled RL for reasoning without a process reward model or tree search. Why deliberately keep the RL recipe that simple?](kimi-k1-scaled-rl-reasoning-without-42a9c3.md) | moonshot-kimi |
| [Why does long-horizon agentic RL need a disaggregated, asynchronous design (as in the slime framework) rather than colocated-synchronous?](long-horizon-agentic-rl-need-disaggregated-bfde27.md) | zhipu-glm |
| [Loss spikes mid-run on a large pretraining job. Walk me through your debugging process.](loss-spikes-mid-run-on-large-6ef404.md) | xai |
| [Walk me through a post-training recipe to turn a pretrained base model into a personalised assistant.](post-training-recipe-turn-pretrained-base-9c5907.md) | meta |
| [Your pretraining loss suddenly diverges at step 300k of a long run. Diagnose and fix it.](pretraining-loss-suddenly-diverges-at-step-4d8844.md) | google-deepmind |
| [How does QLoRA achieve its memory reduction, and what are the quantization trade-offs?](qlora-achieve-memory-reduction-quantization-trade-9103d3.md) | hugging-face |
| [Qwen's reasoning models train with RL using verifiable rewards on maths and code. Why is that preferred over PPO with a learned reward model for these domains?](qwen-reasoning-models-train-with-rl-f83c6e.md) | alibaba-qwen |
| [Qwen3 uses strong-to-weak distillation, bootstrapping smaller models from flagship ones. How does that work and why is it cheaper?](qwen3-uses-strong-weak-distillation-bootstrapping-c340e6.md) | alibaba-qwen |
| [R1-Zero was trained with RL and essentially no SFT first. What did that show, and why did full R1 add SFT back?](r1-zero-was-trained-with-rl-687f04.md) | deepseek |
| [You're building a web-scale pretraining corpus (FineWeb-style). Walk me through the pipeline and how you decide whether each filter earns its place.](re-building-web-scale-pretraining-corpus-d875fb.md) | hugging-face |
| [You're training on tens of thousands of GPUs and hardware fails constantly. How do you keep goodput high?](re-training-on-tens-thousands-gpus-72f9e7.md) | xai |
| [A regional government wants an assistant in a low-resource language with only a few thousand sentences of clean text. How do you adapt a model to it?](regional-government-wants-assistant-low-resource-87a9a7.md) | sarvam |
| [Explain reward hacking in RLHF and how labs address it.](reward-hacking-rlhf-labs-address-b3d7ed.md) | scale-ai |
| [Sarvam-M ships hybrid think/non-think modes and was post-trained with SFT then RLVR. How would you build that, and why RLVR over vanilla RLHF?](sarvam-ships-hybrid-think-non-think-935254.md) | sarvam |
| [How do scaling laws influence the safety evaluation of large models?](scaling-laws-influence-safety-evaluation-large-830e34.md) | anthropic |
| [We sell RL environments. Design one for “book a multi-city trip in a web travel app”, specify the reward, and tell me how you stop the policy hacking it.](sell-rl-environments-one-book-multi-ac8032.md) | scale-ai |
| [Compare SFT, RLHF, DPO and RLVR for improving an instruction-tuned model. What data does each need, and when would you pick which?](sft-rlhf-dpo-rlvr-improving-instruction-20ff9d.md) | scale-ai |
| [You are training an agent model with end-to-end RL in your own harness. Walk through the environment and reward design.](training-agent-model-with-end-end-3a13b2.md) | cognition |
| [How do you build a training dataset without triggering model collapse when much of your data is synthetic?](training-dataset-without-triggering-model-collapse-1642a1.md) | deepseek |
| [Design the training setup for a model that doesn't fit on one accelerator, say 70B parameters on a pod.](training-setup-model-doesn-fit-on-d5907b.md) | google-deepmind |
| [Training a trillion-parameter model, attention logits can blow up and destabilise the run. What is going on, and how does something like MuonClip address it?](training-trillion-parameter-model-attention-logits-6869e8.md) | moonshot-kimi |
| [Explain the LoRA decomposition mathematically. Why does it work, and how do you choose the rank r?](lora-decomposition-mathematically-work-choose-rank-aea84e.md) | — |
| [Walk me through RLHF end to end: reward model, policy optimisation, KL penalty.](rlhf-end-end-reward-model-policy-7ea30e.md) | — |
