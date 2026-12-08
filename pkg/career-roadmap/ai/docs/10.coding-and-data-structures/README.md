---
topic: 10.coding-and-data-structures
question_count: 97
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_synced_at: 2026-09-20
---

# Coding and Data Structures

| Question | Asked at |
| --- | --- |
| [Implement a token-bucket rate limiter, then make it distributed.](token-bucket-rate-limiter-then-make-b326c4.md) | anthropic, openai, xai, cohere |
| [Implement an LRU cache with O(1) get/put, then add TTL.](lru-cache-with-get-put-then-0427aa.md) | openai, xai, alibaba-qwen |
| [Write an async batch processor over an API with concurrency limits, retries with jitter and error isolation.](async-batch-processor-over-api-with-f4f561.md) | anthropic, perplexity |
| [Implement multi-head attention, then convert it to grouped-query attention.](multi-head-attention-then-convert-grouped-d4f03e.md) | mistral, alibaba-qwen |
| [Implement scaled dot-product attention with a causal mask, from scratch, in NumPy or PyTorch.](scaled-dot-product-attention-with-causal-a1e35b.md) | anthropic, amazon-aws |
| [Alien dictionary: determine character ordering from a sorted word list.](alien-dictionary-determine-character-ordering-from-b23f7a.md) | meta |
| [Implement beam search for an autoregressive model. When would an answer engine actually use it?](beam-search-autoregressive-model-answer-engine-43778f.md) | perplexity |
| [Implement the block manager for a paged KV cache: allocate, append, free, and copy-on-write prefix sharing.](block-manager-paged-kv-cache-allocate-7a6a7e.md) | nvidia |
| [Implement a client pool over multiple LLM providers with failover: providers fail, time out, or rate-limit, and callers should just get a completion.](client-pool-over-multiple-llm-providers-4ebec1.md) | perplexity |
| [Closest key: given a dictionary with letter keys and lists of letters as values, find the closest key.](closest-key-given-dictionary-with-letter-06f6b9.md) | google-deepmind |
| [K closest points to origin; top-k frequent elements; minimum number of conference rooms.](closest-points-origin-top-frequent-elements-48c17f.md) | meta |
| [Write code to measure a tokenizer's fertility across languages, and explain what you would do with the result.](code-measure-tokenizer-fertility-across-languages-f69ac7.md) | sarvam |
| [Code a trivial web crawler using Go.](code-trivial-web-crawler-using-go-3db66e.md) | openai |
| [Convert a binary tree to a circular doubly linked list.](convert-binary-tree-circular-doubly-linked-f7b40d.md) | meta |
| [Convert nested stack traces into discrete start and end events.](convert-nested-stack-traces-into-discrete-42a1f3.md) | anthropic |
| [Build core business logic for a toy banking application: a spec that grows in four progressive levels against a black-box evaluator.](core-business-logic-toy-banking-application-4b2ec7.md) | anthropic |
| [Implement the core of an editor text buffer: efficient insert/delete at arbitrary positions and fast line lookup. What structure do you pick?](core-editor-text-buffer-efficient-insert-9053ec.md) | cursor |
| [Create a database ORM, step by step.](create-database-orm-step-by-step-af070d.md) | openai |
| [Create a task scheduler.](create-task-scheduler-184248.md) | anthropic |
| [Debug a program that models infection spread across a social graph.](debug-program-models-infection-spread-across-6fc069.md) | palantir |
| [Why did Hugging Face create safetensors when pickle-based checkpoints already worked everywhere?](did-hugging-face-create-safetensors-pickle-247f1e.md) | hugging-face |
| [Divide two integers without using multiplication, division or modulo. Find the number of connected components in a graph. Check balanced parentheses.](divide-two-integers-without-using-multiplication-91012d.md) | amazon-aws |
| [Write an efficient ring buffer for high-rate sensor data with a fixed memory budget.](efficient-ring-buffer-high-rate-sensor-b8344a.md) | tesla |
| [Find duplicate files in a file system.](find-duplicate-files-file-system-768b1a.md) | cursor |
| [Find and fix a double-counting bug in a function that tallies values in a HashMap.](find-fix-double-counting-bug-function-a0fe07.md) | palantir |
| [Find the minimum window in S which will contain all the characters in T.](find-minimum-window-which-will-contain-8a8e2c.md) | meta |
| [Find the top-K most frequent items in a high-volume event stream with bounded memory.](find-top-most-frequent-items-high-c5d495.md) | amazon-aws |
| [Write a function to compute root-mean-square error given y_pred and y_true lists.](function-compute-root-mean-square-error-4961ae.md) | google-deepmind |
| [Build a function that fetches paginated data from a REST API, handling page size and total-page logic.](function-fetches-paginated-data-from-rest-f1b653.md) | palantir |
| [Given allowed IP ranges as CIDR blocks plus explicit deny ranges, implement is_allowed(ip) efficiently for millions of checks per second.](given-allowed-ip-ranges-as-cidr-a2fa89.md) | databricks |
| [Given annotation sessions as (start, end) timestamps, return the peak number of concurrent annotators and the intervals at peak load.](given-annotation-sessions-as-start-end-513027.md) | scale-ai |
| [Given an array nums of n integers where n > 1, return an output array (product of array except self).](given-array-nums-integers-where-return-27fb3d.md) | meta |
| [Given exports from three customer systems, each with its own customer records, write code to produce one deduplicated set of entities and explain your design.](given-exports-from-three-customer-systems-75139a.md) | palantir |
| [Given a helper method that crawls a URL, write a crawler over a domain: first synchronous, then make it async.](given-helper-method-crawls-url-crawler-ce41f2.md) | anthropic |
| [Given a repository snapshot (path → content), build a Merkle tree and write the function returning which files changed between two snapshots without comparing every file's content.](given-repository-snapshot-path-content-merkle-6db151.md) | cursor |
| [Build a hash tree to organise data in a repository.](hash-tree-organise-data-repository-2ea03d.md) | cursor |
| [You have a stream of billions of events and need the top-K most frequent keys with bounded memory. Exact is impossible: what do you do?](have-stream-billions-events-need-top-8dc1f9.md) | databricks |
| [Here's a CUDA kernel that's 10x slower than expected. Without running it, what are the usual suspects, and how do you confirm each?](here-cuda-kernel-10x-slower-than-d79e4a.md) | nvidia |
| [Here is a scheduler class from a small LLM inference engine. One method, \_admit_requests, is a stub: no spec, no docstring, no tests. Walk me through your first thirty minutes.](here-scheduler-class-from-small-llm-ee90bf.md) | xai |
| [Write the host-side runtime that feeds a deterministic accelerator across many chips. What is genuinely hard about it?](host-side-runtime-feeds-deterministic-accelerator-7e1b29.md) | groq |
| [Infection-spread simulation.](infection-spread-simulation-3b4ec9.md) | openai |
| [You inherit an 800-line pipeline script from a previous deployment. It's slow and occasionally produces wrong numbers. The original author is gone. Go.](inherit-800-line-pipeline-script-from-2920c4.md) | palantir |
| [Design the IR and pass pipeline for a compiler targeting a spatial dataflow accelerator. Where does the memory-residency decision live, and why?](ir-pass-pipeline-compiler-targeting-spatial-b28875.md) | groq |
| [Write an iterator class that lazily flattens an arbitrarily nested list of lists/integers: no generators, explicit state.](iterator-class-lazily-flattens-arbitrarily-nested-9fc683.md) | xai |
| [Implement a KV cache and single-step decode.](kv-cache-single-step-decode-0e96e9.md) | moonshot-kimi |
| [Live coding: build the prompt for the next turn under a fixed token budget. The catch is our prefix cache.](live-coding-prompt-next-turn-under-f9528f.md) | character-ai |
| [Low-level design: sketch the classes and interfaces for the tool-calling layer of an agent host, where tools can come from native code, an OpenAPI spec, or an MCP server.](low-level-sketch-classes-interfaces-tool-4b7e7a.md) | microsoft |
| [Build an in-memory database: SET/GET/DELETE first, then filtered scans, then TTL with timestamps, then file compaction.](memory-database-set-get-delete-first-04a55b.md) | anthropic |
| [Design and implement an in-memory key-value store supporting set, transactional begin, commit and abort.](memory-key-value-store-supporting-set-66d34d.md) | openai |
| [Build an in-memory key-value store with SET/GET/DELETE, then add transactions with BEGIN/COMMIT/ROLLBACK, including nested transactions.](memory-key-value-store-with-set-07ae25.md) | xai |
| [Merge ranked results from N connector shards into a global top-k, applying a per-user permission filter. Do it efficiently.](merge-ranked-results-from-connector-shards-ba56a5.md) | glean |
| [Implement a minimal agent loop with tool dispatch, error handling and a step budget.](minimal-agent-loop-with-tool-dispatch-dc751c.md) | cognition |
| [A model passes bit-exact against the functional simulator on one chip but produces wrong output at rack scale. How do you find it?](model-passes-bit-exact-against-functional-2af9bb.md) | groq |
| [A model runs fine in FP32 but produces garbage after conversion to FP16. Debug it.](model-runs-fine-fp32-but-produces-6e79a2.md) | nvidia |
| [You need to embed millions of text chunks. The embedding service takes batches with a max batch size and a max total-token limit. Write the batcher and make it fast.](need-embed-millions-text-chunks-embedding-1cb4bb.md) | perplexity |
| [You need to run an LLM call over 50,000 documents. The API allows ~100 concurrent requests and occasionally returns 429s and timeouts. Write the Python.](need-run-llm-call-over-50-17f9b2.md) | anthropic |
| [Implement non-maximum suppression. Then vectorise it.](non-maximum-suppression-then-vectorise-dd4e7d.md) | tesla |
| [In NumPy, compute minADE and minFDE for multi-modal trajectory predictions with variable-length ground truth. No Python loops.](numpy-compute-minade-minfde-multi-modal-627f7f.md) | waymo |
| [Build an OOP system for managing courses, grades and students.](oop-system-managing-courses-grades-students-f4c662.md) | anthropic |
| [Our compiler statically schedules every instruction and every chip-to-chip transfer. What does that compiler need to know that an NVCC-style compiler does not, and what breaks when it's wrong?](our-compiler-statically-schedules-every-instruction-e7aa09.md) | groq |
| [Pair-programming: build a service that takes a user question, enriches it with data from a third-party API, and answers via a chat-model API. How do you structure it?](pair-programming-service-takes-user-question-846def.md) | mistral |
| [Paired coding: write a chunker for a legal document that never splits a clause and carries enough context that a retrieved chunk is self-contained.](paired-coding-chunker-legal-document-never-ed9a2a.md) | harvey |
| [How would you parallelise this task? (Concurrency and data mutation come up repeatedly across rounds.)](parallelise-task-concurrency-data-mutation-come-76ed79.md) | anthropic |
| [Parse bigrams: extract two-word phrases from strings for NLP feature engineering.](parse-bigrams-extract-two-word-phrases-8af2c5.md) | google-deepmind |
| [Print the top view of nodes in a binary tree.](print-top-view-nodes-binary-tree-5e6502.md) | cursor |
| [Write a Python function that displays the first n Fibonacci numbers.](python-function-displays-first-fibonacci-numbers-b18a09.md) | openai |
| [Qwen2.5-Coder trains with repository-level fill-in-the-middle using tokens like <\|fim_prefix\|>, <\|fim_suffix\|>, <\|repo_name\|>. Write the function that formats a repo-level FIM example, and explain why repo-level beats file-level.](qwen2-coder-trains-with-repository-level-f962c7.md) | alibaba-qwen |
| [Build a rate limiter. Every ten minutes I add a requirement: per-tenant limits, burst allowances, then a sliding window. How do you keep the code from collapsing?](rate-limiter-every-ten-minutes-add-72b8a4.md) | anthropic |
| [You're handed a small unfamiliar agent codebase. Users report it sometimes confirms an order that was never actually placed. How do you debug it?](re-handed-small-unfamiliar-agent-codebase-02f212.md) | sierra |
| [You're ingesting millions of web pages a day. Detect near-duplicates (same article, different boilerplate) efficiently.](re-ingesting-millions-web-pages-day-099dfc.md) | perplexity |
| [You are receiving an unbounded stream of event IDs. Return the k most frequent IDs seen so far, at any point, with bounded memory.](receiving-unbounded-stream-event-ids-return-a678a3.md) | google-deepmind |
| [Refactor bad code: here are ~120 lines of working but messy code with passing tests. Improve the architecture without breaking them. What do you change first?](refactor-bad-code-here-120-lines-f9daba.md) | openai |
| [Regular expression matching with '.' and '\*'.](regular-expression-matching-with-6d0962.md) | meta |
| [Serialize and deserialize a binary tree.](serialize-deserialize-binary-tree-f10b85.md) | meta |
| [Write the server-side handler for streaming token generation. Handle client disconnects correctly.](server-side-handler-streaming-token-generation-24b8a9.md) | together-ai |
| [Write a service that proxies streaming TTS to a browser and cancels cleanly when the user navigates away.](service-proxies-streaming-tts-browser-cancels-9c0e5d.md) | elevenlabs |
| [Implement a set of shape classes that compute area, then extend them to handle a new shape.](set-shape-classes-compute-area-then-3506bd.md) | palantir |
| [A Spark job joining a 2 TB fact table to a 50 GB dimension table has one straggler task running 100x longer than the rest. Diagnose and fix it.](spark-job-joining-tb-fact-table-26bcd1.md) | databricks |
| [SQL: determine whether any user has overlapping subscription date ranges.](sql-determine-whether-any-user-has-010ece.md) | anthropic |
| [SQL: write a query to find the top five pairs of products most frequently purchased together.](sql-query-find-top-five-pairs-e1f9ce.md) | anthropic |
| [Write a SQL query that joins and aggregates across tables to answer a business question.](sql-query-joins-aggregates-across-tables-ff85e6.md) | palantir |
| [SQL: return each employee's current salary after an ETL error inserted a new salary row every year.](sql-return-each-employee-current-salary-1374d8.md) | anthropic |
| [Write a streaming SSE/JSON parser that handles arbitrary chunk boundaries.](streaming-sse-json-parser-handles-arbitrary-7bb843.md) | cohere |
| [Implement a streaming top-k with a bounded-memory sketch; implement a sliding-window rate counter.](streaming-top-with-bounded-memory-sketch-30cf13.md) | consumer-ml |
| [A Structured Streaming job reads Kafka and writes to a Delta table. The cluster is killed mid-batch and restarts. Does the customer get duplicate rows? Explain at the level of the checkpoint and the transaction log.](structured-streaming-job-reads-kafka-writes-1715da.md) | databricks |
| [Build the task-lifecycle core of an annotation platform. Start simple; I'll add consensus of k annotators, then priority re-review, then annotator cooldowns.](task-lifecycle-core-annotation-platform-start-850d15.md) | scale-ai |
| [Implement a text chunker with overlap that never splits a semantic unit.](text-chunker-with-overlap-never-splits-e10634.md) | harvey |
| [Implement a thread-safe batching logger: many producer threads call log(msg); a background thread flushes batches of up to 100 messages every second or when full.](thread-safe-batching-logger-many-producer-67e501.md) | databricks |
| [Design a token-based rate limiter for a multi-tenant LLM API. Implement the core, then tell me what changes when it's distributed.](token-based-rate-limiter-multi-tenant-e0a359.md) | cohere |
| [Implement “top-k most frequent search queries” over a large query log, then tell me what breaks when the log becomes an unbounded stream across many machines.](top-most-frequent-search-queries-over-9ac645.md) | microsoft |
| [Implement top-k, top-p and temperature sampling over a logits vector.](top-top-temperature-sampling-over-logits-db6cc8.md) | apple |
| [`transformers` famously repeats code: each model gets its own self-contained modeling file. Defend that decision, then critique it.](transformers-famously-repeats-code-each-model-0fd246.md) | hugging-face |
| [Two-part warm-up: given a stream of user actions, return the k most engaged-with items. Then: why might your heap solution be the wrong choice in production?](two-part-warm-up-given-stream-04aa2a.md) | meta |
| [Implement a UI from a mockup with provided CSS and API.](ui-from-mockup-with-provided-css-1a1e37.md) | openai |
| [A user loads a 2 TB dataset with `datasets` on a 64 GB RAM machine and it works. How? And when does it stop working?](user-loads-tb-dataset-with-datasets-2c6324.md) | hugging-face |
| [Implement BPE training and encoding from scratch.](bpe-training-encoding-from-scratch-588bec.md) | — |
| [Implement cosine similarity search over embeddings, then explain why you would not ship it.](cosine-similarity-search-over-embeddings-then-532b6d.md) | — |
