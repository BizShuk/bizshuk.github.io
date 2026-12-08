---
topic: 6.evaluation-and-observability
question_count: 48
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_synced_at: 2026-09-20
---

# Evaluation and Observability

| Question | Asked at |
| --- | --- |
| [How would you evaluate an agent, as opposed to a single model response?](evaluate-agent-as-opposed-single-model-a31a39.md) | moonshot-kimi, zhipu-glm, scale-ai, cognition |
| [What is benchmark contamination and how do you guard against it?](benchmark-contamination-guard-against-6e3fad.md) | zhipu-glm, alibaba-qwen, scale-ai |
| [How do you detect and measure hallucinations in a production RAG system?](detect-measure-hallucinations-production-rag-system-6e4f4c.md) | anthropic, openai, cursor |
| [How do you build an eval set when there is no labelled ground truth and experts are expensive?](eval-set-there-no-labelled-ground-993ef1.md) | cohere, harvey |
| [After a foundation-model version upgrade, your production agent's escalation rate doubles overnight. Walk me through your response.](after-foundation-model-version-upgrade-production-e5fe59.md) | sierra |
| [Your agent passes 92% of eval tasks. Why might that number be misleading, and what would you measure instead?](agent-passes-92-eval-tasks-might-6c8519.md) | sierra |
| [Your annotators have no ground truth: the tasks are subjective preference judgments. How do you measure and improve label quality?](annotators-have-no-ground-truth-tasks-235dc1.md) | scale-ai |
| [How would you benchmark an LLM agent's tool use, say, for enterprise workflows composing 10+ APIs?](benchmark-llm-agent-tool-use-say-c00c76.md) | scale-ai |
| [Why do benchmark scores improve while users say the system got worse? Enumerate the reasons.](benchmark-scores-improve-while-users-say-c0e660.md) | cognition |
| [A customer says “the model got worse” after you upgraded model versions in their deployment. How do you verify and respond?](customer-says-model-got-worse-after-d1ff39.md) | openai |
| [How would you decide an LLM-powered assistant is ready to launch to millions of customers?](decide-llm-powered-assistant-ready-launch-db7f6d.md) | amazon-aws |
| [Disengagement rate is a weak proxy. How would you actually measure whether an autonomy release is safer than the last one?](disengagement-rate-weak-proxy-actually-measure-3b64d2.md) | tesla |
| [Disengagement rate is a weak safety proxy. How would you actually measure whether the Driver is safe enough to ship?](disengagement-rate-weak-safety-proxy-actually-98c172.md) | waymo |
| [Edit rate is the obvious measure of clinician trust. What does it hide, and what would you instrument instead?](edit-rate-obvious-measure-clinician-trust-a30d54.md) | abridge |
| [Engagement metrics and wellbeing metrics disagree. How do you build a system that resolves that?](engagement-metrics-wellbeing-metrics-disagree-system-ff8621.md) | character-ai |
| [An enterprise customer reports that responses from your deployed system have gotten slow. Walk me through the diagnosis.](enterprise-customer-reports-responses-from-deployed-93d45b.md) | openai |
| [An enterprise customer wants to deploy your RAG system but has no labelled data. How do you evaluate it before and after launch?](enterprise-customer-wants-deploy-rag-system-43d80c.md) | cohere |
| [An eval pipeline you own suddenly reports a 6-point drop for a customer's model between Tuesday and Wednesday. The model didn't change. Debug it.](eval-pipeline-own-suddenly-reports-point-b63aa6.md) | scale-ai |
| [How would you evaluate an agentic coding model on SWE-bench and τ-bench style benchmarks without fooling yourself?](evaluate-agentic-coding-model-on-swe-35abcf.md) | zhipu-glm |
| [How would you evaluate answer quality for an answer engine, continuously and at scale, with both automated and human signals?](evaluate-answer-quality-answer-engine-continuously-43325f.md) | perplexity |
| [How would you evaluate an autonomous software engineering agent? Explain why SWE-bench pass rates mislead.](evaluate-autonomous-software-engineering-agent-swe-ea2b61.md) | cognition |
| [How do you evaluate a code-editing model before shipping it? Design the offline and online eval story for tab or agent edits.](evaluate-code-editing-model-before-shipping-43d87b.md) | cursor |
| [How would you evaluate an Indic LLM properly? Why is running translated English benchmarks not enough?](evaluate-indic-llm-properly-running-translated-a12d2f.md) | sarvam |
| [How do you evaluate an LLM workflow before and after giving it access to production operations?](evaluate-llm-workflow-before-after-giving-997d4f.md) | palantir |
| [How do you evaluate a manipulation policy when every trial costs robot time and every failure has physical consequences?](evaluate-manipulation-policy-every-trial-costs-ea2679.md) | figure-ai |
| [How would you evaluate a meeting-summarisation feature before shipping it to a hundred million users?](evaluate-meeting-summarisation-feature-before-shipping-1d008c.md) | microsoft |
| [Design the evaluation framework for an enterprise AI assistant when you cannot look at customer data.](evaluation-framework-enterprise-ai-assistant-cannot-a91aea.md) | glean |
| [Build the evaluation harness for a new frontier model release. What does it need to do?](evaluation-harness-new-frontier-model-release-4737c0.md) | google-deepmind |
| [How would you build the evaluation system for a Meta AI assistant before and after each model release?](evaluation-system-meta-ai-assistant-before-c6871d.md) | meta |
| [How would you design an experiment to test for a specific emergent capability or bias in a large language model?](experiment-test-specific-emergent-capability-bias-1978e3.md) | anthropic |
| [Kimi K2 targets agentic and coding tasks. How would you evaluate whether an agentic model is actually good, beyond a single benchmark number?](kimi-k2-targets-agentic-coding-tasks-167d64.md) | moonshot-kimi |
| [Design an LLM-as-judge evaluation. What are its known biases and how do you correct for them?](llm-as-judge-evaluation-known-biases-4f885a.md) | perplexity |
| [Do 1 million Seattle ride trips suffice to build an accurate ETA prediction model? How would you decide?](million-seattle-ride-trips-suffice-accurate-1e9bf1.md) | google-deepmind |
| [How do you monitor a deployed ranking model for drift, and what triggers a retrain?](monitor-deployed-ranking-model-drift-triggers-dce46a.md) | consumer-ml |
| [A new frontier model is released and scores better on your benchmarks. What happens before it reaches customers?](new-frontier-model-released-scores-better-27b9b6.md) | harvey |
| [Design online evaluation: what do you log, what do you sample, and what do you A/B?](online-evaluation-log-sample-ac19ea.md) | perplexity |
| [Qwen ships open weights that top public leaderboards. As the release engineer, how do you make sure the benchmark numbers are trustworthy and not contaminated?](qwen-ships-open-weights-top-public-fcd2b9.md) | alibaba-qwen |
| [You're shipping notification summarization to hundreds of millions of users in 30+ locales, and you cannot log user content. Design the evaluation and regression-detection story.](re-shipping-notification-summarization-hundreds-millions-2df86d.md) | apple |
| [Design the regression gate that decides whether a prompt or model change ships.](regression-gate-decides-whether-prompt-model-7560dc.md) | anthropic |
| [You ship a policy to 300 robots. It works in the lab and degrades in the field. Debug it.](ship-policy-300-robots-works-lab-df18a0.md) | figure-ai |
| [How do you build a simulator you would trust to gate a release?](simulator-trust-gate-release-21d2be.md) | waymo |
| [The space of possible conversations is effectively infinite. How do you evaluate a conversational agent before launch?](space-possible-conversations-effectively-infinite-evaluate-27dca5.md) | sierra |
| [Take a working GenAI agent prototype to production for an enterprise. What's your checklist between demo and launch?](take-working-genai-agent-prototype-production-016225.md) | databricks |
| [Two days before a release decision, simulation shows a 15% increase in hard-braking events in one scenario cluster. Walk me through what you do.](two-days-before-release-decision-simulation-d7d76a.md) | waymo |
| [Two good clinicians write different notes for the same visit. So how do you evaluate note quality at all?](two-good-clinicians-different-notes-same-70c81b.md) | abridge |
| [Users complain that characters drift out of persona after a long session. Diagnose it.](users-complain-characters-drift-out-persona-bf5da0.md) | character-ai |
| [How do you manage prompt versioning and rollbacks in production?](manage-prompt-versioning-rollbacks-production-2adb72.md) | — |
| [What observability does a production LLM system need: traces, spans, costs, feedback?](observability-production-llm-system-need-traces-513708.md) | — |
