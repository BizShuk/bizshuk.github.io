---
topic: 9.ai-system-design
question_count: 82
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_synced_at: 2026-09-20
---

# AI System Design

| Question | Asked at |
| --- | --- |
| [Design an enterprise RAG assistant over 10M documents with per-user permissions.](enterprise-rag-assistant-over-10m-documents-906784.md) | openai, microsoft, amazon-aws, databricks, scale-ai |
| [Design the serving stack for a consumer chat assistant at hundreds of millions of users.](serving-stack-consumer-chat-assistant-at-d335d1.md) | anthropic, openai, meta, xai |
| [Design a customer-support agent that can take real actions, with escalation to humans.](customer-support-agent-can-take-real-17f6aa.md) | consumer-ml, sierra |
| [Design an LLM gateway: routing across providers, failover, caching, budgets and rate limits.](llm-gateway-routing-across-providers-failover-5fd455.md) | perplexity, palantir |
| [Design a Text-to-SQL system over a warehouse with thousands of tables.](text-sql-system-over-warehouse-with-0d4141.md) | databricks, palantir |
| [Design an agent that can take actions in a spreadsheet (“insert a pivot table of Q3 sales by region”): orchestration, tools and failure handling.](agent-can-take-actions-spreadsheet-insert-db202e.md) | microsoft |
| [Your agent model outputs an edited version of a 500-line file. Applying it verbatim is slow and error-prone. How do you make “apply” fast and reliable?](agent-model-outputs-edited-version-500-a8615a.md) | cursor |
| [An agent needs to iterate on code (run builds, tests, lints) without disturbing what the user sees in their editor. Architect that.](agent-needs-iterate-on-code-run-72b021.md) | cursor |
| [How does an answer engine handle breaking news: a query about something that happened 20 minutes ago?](answer-engine-handle-breaking-news-query-de635f.md) | perplexity |
| [Design an answer engine: a user types a question and gets a cited, streamed answer. Your end-to-end budget is 3 seconds to a complete short answer.](answer-engine-user-types-question-gets-4dd61b.md) | perplexity |
| [Design APIs for developers to access Anthropic's models securely and efficiently.](apis-developers-access-anthropic-models-securely-825672.md) | anthropic |
| [Design AutoGLM end to end: a cloud service letting users delegate multi-step phone tasks (“order my usual coffee”) to an autonomous agent. Architecture and failure modes.](autoglm-end-end-cloud-service-letting-2bea56.md) | zhipu-glm |
| [A bank wants the whole stack (model, RAG, agents) deployed air-gapped on their own GPUs. What actually changes versus your SaaS?](bank-wants-whole-stack-model-rag-b8e87c.md) | cohere |
| [Design a classifier that predicts the optimal moment to insert a commercial break in a video.](classifier-predicts-optimal-moment-insert-commercial-487599.md) | google-deepmind |
| [Design the Claude chat service.](claude-chat-service-896f07.md) | anthropic |
| [Design a code assistant: repo indexing, context assembly, edit application, evaluation.](code-assistant-repo-indexing-context-assembly-8db1ef.md) | cursor |
| [Design Comet's hybrid browser architecture combining on-device privacy with cloud AI assistance.](comet-hybrid-browser-architecture-combining-on-df4272.md) | perplexity |
| [Design a connector framework that syncs content and permissions from 100+ SaaS apps into one index.](connector-framework-syncs-content-permissions-from-7259c0.md) | glean |
| [Design a content-moderation system combining classifiers and LLMs.](content-moderation-system-combining-classifiers-llms-f2ee28.md) | meta |
| [Design a content recommendation system for a streaming catalogue, including cold-start for new titles and new users.](content-recommendation-system-streaming-catalogue-including-2525f4.md) | consumer-ml |
| [Design a Copilot feature that answers questions over a user's work email, documents and meetings, without ever leaking content the user can't access.](copilot-feature-answers-questions-over-user-b7f3f3.md) | microsoft |
| [Design Cursor's tab (next-edit prediction) system: it must feel instant (sub-100 ms perceived latency) for millions of daily users.](cursor-tab-next-edit-prediction-system-89c772.md) | cursor |
| [Design the data engine: fleet triggers → upload → labelling → retraining → shadow-mode validation → release.](data-engine-fleet-triggers-upload-labelling-48e914.md) | tesla |
| [Devin runs asynchronously in the cloud; Windsurf's Cascade runs in the editor next to the user. What actually changes between those two products, technically?](devin-runs-asynchronously-cloud-windsurf-cascade-fc2b1b.md) | cognition |
| [Design discovery and search across millions of user-created characters.](discovery-search-across-millions-user-created-3ef898.md) | character-ai |
| [Design a distributed search system for 1 billion documents at 1 million QPS.](distributed-search-system-billion-documents-at-2adfd6.md) | anthropic |
| [Design a document-intelligence pipeline: scanned PDFs in, structured fields out, at 10M documents.](document-intelligence-pipeline-scanned-pdfs-structured-d50aa1.md) | palantir |
| [Design dynamic pricing / surge for a two-sided marketplace and describe the feedback loops that can go wrong.](dynamic-pricing-surge-two-sided-marketplace-4815c7.md) | consumer-ml |
| [Design an end-to-end classification pipeline for Marketplace listings.](end-end-classification-pipeline-marketplace-listings-65256d.md) | meta |
| [Design an end-to-end pipeline producing RLHF preference data for a frontier lab: 100k prompt-response comparisons a week, with quality guarantees.](end-end-pipeline-producing-rlhf-preference-03bdd0.md) | scale-ai |
| [Design the ETA prediction system for a ride-hailing marketplace. What features, what model, how do you serve it in <100 ms?](eta-prediction-system-ride-hailing-marketplace-0f4fce.md) | consumer-ml |
| [Design the execution environment for thousands of concurrent cloud coding agents. It must survive the agent waiting forty minutes for CI.](execution-environment-thousands-concurrent-cloud-coding-7e9853.md) | cognition |
| [Design a file-sharing / distribution system.](file-sharing-distribution-system-93616f.md) | anthropic |
| [Design a fraud-detection system with heavy class imbalance and an adversarial opponent.](fraud-detection-system-with-heavy-class-12fdca.md) | consumer-ml |
| [Glean's ranking leans on a knowledge graph of people, content and activity. How would you build that graph, and how does it improve retrieval beyond embedding similarity?](glean-ranking-leans-on-knowledge-graph-6e8f91.md) | glean |
| [You have 10 hours of demonstrations for a new task and budget for 50 more. How do you decide what to collect, and what return do you expect?](have-10-hours-demonstrations-new-task-03a13f.md) | figure-ai |
| [You have dozens of ranking signals and a brand-new tenant with zero interaction data. How do you rank, and how do you improve?](have-dozens-ranking-signals-brand-new-55134e.md) | glean |
| [You have hundreds of millions of fleet miles. How do you find and use the rare scenarios that matter?](have-hundreds-millions-fleet-miles-find-9d2af2.md) | waymo |
| [Design the Hugging Face Hub: millions of git repos where individual files are tens to hundreds of GB.](hugging-face-hub-millions-git-repos-b03ef4.md) | hugging-face |
| [How would you improve product search results, focusing on the fraction of relevant documents retrieved (recall)?](improve-product-search-results-focusing-on-b90415.md) | google-deepmind |
| [How would you index a 100k-file monorepo so an AI editor can retrieve relevant context, and keep the index fresh as the user edits?](index-100k-file-monorepo-so-ai-d903a9.md) | cursor |
| [Justify using a neural network for a given problem: what do you need to know about the network, dataset, timeline and business context?](justify-using-neural-network-given-problem-b34c6a.md) | google-deepmind |
| [Design a language translation model / service.](language-translation-model-service-6240c4.md) | meta |
| [Design an LLM-powered customer-support assistant on top of an existing help centre, with escalation to humans.](llm-powered-customer-support-assistant-on-ecc9ca.md) | consumer-ml |
| [How would you build an LLM-powered enterprise search system?](llm-powered-enterprise-search-system-5c2ca0.md) | openai |
| [Design a meeting assistant: recording, diarisation, summary, action items, integrations.](meeting-assistant-recording-diarisation-summary-action-51bf0d.md) | microsoft |
| [Design an in-memory database. / Design Slack.](memory-database-slack-2da885.md) | openai |
| [Design the ML components behind an Instagram Story feature.](ml-components-behind-instagram-story-feature-6112bd.md) | meta |
| [The model is streaming a multi-file edit while the user keeps typing in one of those files. How do you apply the edits without corrupting the buffer?](model-streaming-multi-file-edit-while-e1195a.md) | cursor |
| [Design a multi-tenant inference platform that serves many foundation models to thousands of customers (Bedrock-shaped).](multi-tenant-inference-platform-serves-many-a7734f.md) | amazon-aws |
| [Design an on-prem deployment of an open-weight model for a European bank that cannot send data to any external API.](on-prem-deployment-open-weight-model-c85b89.md) | mistral |
| [You are opening in a new city. Structure the safety case.](opening-new-city-structure-safety-case-052587.md) | waymo |
| [We pair LPX decode accelerators with NVIDIA GPUs doing prefill and attention. Design the serving path across those two machines.](pair-lpx-decode-accelerators-with-nvidia-78635e.md) | groq |
| [Design “people you may know” / job-recommendation ranking at a professional network's scale.](people-may-know-job-recommendation-ranking-3de881.md) | consumer-ml |
| [Design a personalised feed ranking system with a two-stage candidate generation and ranking architecture.](personalised-feed-ranking-system-with-two-290670.md) | consumer-ml |
| [Design a personalised news-feed ranking system / the “next post” logic for Facebook's feed.](personalised-news-feed-ranking-system-next-03c6e8.md) | meta |
| [Design a personalised recommendation system for rental listings using demographics, property metadata, amenities, price, reviews and location.](personalised-recommendation-system-rental-listings-using-79a12b.md) | google-deepmind |
| [Your platform must support multiple LLM providers, including deployments in restricted environments where only some models are available. How do you architect model selection?](platform-must-support-multiple-llm-providers-75c6f0.md) | palantir |
| [Design a podcast search engine with transcript indexing. / Design a recommendation algorithm for type-ahead search.](podcast-search-engine-with-transcript-indexing-778c39.md) | nvidia |
| [Present the architecture for a workflow reviewing 5,000 contracts against an 18-question diligence checklist, returning a review grid.](present-architecture-workflow-reviewing-000-contracts-21592d.md) | harvey |
| [Design a private LLM benchmark and leaderboard (SEAL-style). How do you keep it trustworthy as labs optimise against it?](private-llm-benchmark-leaderboard-seal-style-3366f8.md) | scale-ai |
| [Design the ranking system combining BM25, dense retrieval and LLM reranking across multiple indexes.](ranking-system-combining-bm25-dense-retrieval-22090d.md) | perplexity |
| [Design a real-time voice agent for a citizen helpline in Hindi and three regional languages, targeting sub-250 ms perceived latency over a phone line.](real-time-voice-agent-citizen-helpline-240618.md) | sarvam |
| [Design a recommendation system for Facebook Ads, and an evaluation framework for ads ranking.](recommendation-system-facebook-ads-evaluation-framework-975ad5.md) | meta |
| [Design the recommendation system for Instagram Reels.](recommendation-system-instagram-reels-35f1a6.md) | meta |
| [How would you design a recommendation system to suggest books to users? How would you model a warehouse inventory problem?](recommendation-system-suggest-books-users-model-668b72.md) | amazon-aws |
| [Design the retrieval pipeline pulling from 100B web pages with sub-second latency and freshness guarantees.](retrieval-pipeline-pulling-from-100b-web-ca8c50.md) | perplexity |
| [Design the routing layer that decides whether a user request is handled on-device, by a first-party server model, or by a third-party model.](routing-layer-decides-whether-user-request-f0aa6d.md) | apple |
| [Design semantic search over a large product catalogue.](semantic-search-over-large-product-catalogue-3398d6.md) | character-ai |
| [Design the serverless inference layer: any of thousands of Hub models can receive a request at any moment.](serverless-inference-layer-any-thousands-hub-9c53fc.md) | hugging-face |
| [Design a serverless inference platform serving 100+ open models on a shared GPU fleet.](serverless-inference-platform-serving-100-open-6c2cbd.md) | together-ai |
| [Design the serving stack for a ChatGPT-scale consumer assistant: hundreds of millions of weekly users, streaming chat, multiple model tiers.](serving-stack-chatgpt-scale-consumer-assistant-f75969.md) | openai |
| [Design the serving stack for a consumer chatbot with real-time search over a social-media firehose.](serving-stack-consumer-chatbot-with-real-5bd4a6.md) | xai |
| [Design the serving system for a multimodal assistant (text + image in, streaming text out) at hundreds of millions of users.](serving-system-multimodal-assistant-text-image-3d8358.md) | google-deepmind |
| [Design a system that enables a large language model to handle multiple questions in a single thread.](system-enables-large-language-model-handle-f94c9c.md) | anthropic |
| [Design a system that finds driving segments similar to a given one across the entire fleet archive.](system-finds-driving-segments-similar-given-003267.md) | waymo |
| [Design a system to schedule jobs in a distributed environment.](system-schedule-jobs-distributed-environment-f8f56a.md) | openai |
| [Design the teleoperation data pipeline. Why is data collection the bottleneck in robotics rather than compute?](teleoperation-data-pipeline-data-collection-bottleneck-b7d9d2.md) | figure-ai |
| [A user says “send Maya the photos from Saturday's hike.” Design the on-device path from that utterance to a structured app action with resolved parameters.](user-says-send-maya-photos-from-428aff.md) | apple |
| [Design a visual search system: user uploads an image, you return visually similar in-catalogue items.](visual-search-system-user-uploads-image-7931a7.md) | consumer-ml |
| [Design and build a webhook delivery system that reliably delivers events to customer-registered URLs.](webhook-delivery-system-reliably-delivers-events-a72fdf.md) | openai |
| [Walk me through writing a finished note back into Epic. What goes wrong?](writing-finished-note-back-into-epic-3aaaa2.md) | abridge |
