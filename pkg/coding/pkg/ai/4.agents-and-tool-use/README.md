---
topic: 4.agents-and-tool-use
question_count: 58
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_synced_at: 2026-09-22
---

# Agents and Tool Use

| Question | Asked at |
| --- | --- |
| [What is the difference between structured output and function calling?](difference-structured-output-function-calling-fe4937.md) | mistral, apple |
| [How do you handle tool-call errors, timeouts and retries in an agentic loop?](handle-tool-call-errors-timeouts-retries-362829.md) | openai, cognition |
| [Design human-in-the-loop approval for an agent that takes consequential actions.](human-loop-approval-agent-takes-consequential-ee1322.md) | openai, palantir |
| [How many tools is too many? How do you design tool schemas an LLM can actually use correctly?](many-tools-too-many-tool-schemas-ebfa2d.md) | anthropic, cognition |
| [Design an agent that automates an enterprise workflow, say, drafting RFP responses from internal documents and a CRM. What does “enter-prise-grade” add?](agent-automates-enterprise-workflow-say-drafting-821a1e.md) | cohere |
| [Your agent drifts after a long run and confidently works on the wrong thing. Diagnose it.](agent-drifts-after-long-run-confidently-2120cc.md) | cognition |
| [Design an agent that operates a web browser to complete multi-step tasks. How do you make it reliable enough to ship?](agent-operates-web-browser-complete-multi-99a05b.md) | amazon-aws |
| [Design agent orchestration across dozens of connected SaaS systems. Where is authorization enforced, and why can it not live in the model?](agent-orchestration-across-dozens-connected-saas-d126bd.md) | glean |
| [Your agent spends over half its first turn just finding the relevant code. How do you fix that?](agent-spends-over-half-first-turn-f1b5a1.md) | cognition |
| [Design an agent that takes actions in enterprise tools (file a Jira ticket, draft an email) on a user's behalf. How do you handle permissions and evaluate it?](agent-takes-actions-enterprise-tools-file-65962c.md) | glean |
| [Design an agent that takes a draft NDA and returns a redlined Word document reflecting the firm's playbook, not a chat response.](agent-takes-draft-nda-returns-redlined-895292.md) | harvey |
| [Design an agentic AI system that can autonomously adapt to new tasks.](agentic-ai-system-can-autonomously-adapt-9ef228.md) | cursor |
| [AutoGLM and CogAgent operate real GUIs from screenshots over tens of steps. Design the agent: perception, action space, and error recovery for a 50-step task.](autoglm-cogagent-operate-real-guis-from-24fcca.md) | zhipu-glm |
| [You are building a production agent that calls tools (function calling). What makes the loop reliable enough to ship?](building-production-agent-calls-tools-function-599bb4.md) | openai |
| [Cognition published an argument against multi-agent systems and later published what actually works. Reconcile those two positions.](cognition-published-argument-against-multi-agent-5a6cc6.md) | cognition |
| [Design a customer-facing agent for an airline that can cancel and rebook flights. How do you keep it from violating fare policy?](customer-facing-agent-airline-can-cancel-f3b3f8.md) | sierra |
| [How does function calling actually work with an LLM, and how do you make it reliable enough for production agents?](function-calling-actually-work-with-llm-2e1bc6.md) | mistral |
| [Design the harness for an agent that makes multi-file changes from a natural-language task. How do you keep it from wrecking a codebase?](harness-agent-makes-multi-file-changes-b7fee2.md) | cursor |
| [You have eight hours to build a coding agent from scratch. Describe what you build and, more importantly, what you cut.](have-eight-hours-coding-agent-from-a95ef4.md) | cognition |
| [Design the human-handoff path for a customer-service agent. When should it escalate, and what does a good handoff look like?](human-handoff-path-customer-service-agent-92756f.md) | sierra |
| [Design an LLM agent that files and updates work orders in a customer's ERP: real writes to a production system. How do you make that safe?](llm-agent-files-updates-work-orders-ff5646.md) | palantir |
| [LLMs are non-deterministic, but a refund over $200 must never be auto-approved. Where's the line between prompting and code?](llms-non-deterministic-but-refund-over-fa2d23.md) | sierra |
| [How do you make an agent's actions reversible, or at least auditable, in a production system?](make-agent-actions-reversible-at-least-618b2d.md) | palantir |
| [What matters more for an agentic coding tool like Claude Code: the model or the harness? Design the loop.](matters-more-agentic-coding-tool-like-d70e9e.md) | anthropic |
| [What is MCP (Model Context Protocol) and how does it differ from traditional function calling?](mcp-model-context-protocol-differ-from-5de713.md) | microsoft |
| [Design memory for a long-running agent: what do you store, where, and how do you retrieve it?](memory-long-running-agent-store-where-18323b.md) | anthropic |
| [How does multi-agent orchestration work, and when does it break down?](multi-agent-orchestration-work-break-down-59999f.md) | cognition |
| [Your on-device model must emit valid, schema-conforming tool calls. How do you guarantee validity rather than hope for it?](on-device-model-must-emit-valid-cb0feb.md) | apple |
| [What is an ontology in the Palantir sense, and why put LLM agents on top of one instead of on raw tables and documents?](ontology-palantir-sense-put-llm-agents-52adda.md) | palantir |
| [You're dropped into an unfamiliar multi-file codebase with a failing behaviour and an LLM assistant available. Walk me through how you'd fix it.](re-dropped-into-unfamiliar-multi-file-8a1a4d.md) | meta |
| [Design a service that turns the conversation into draft orders: labs, imaging, referrals, prescriptions, via tool calls against the EHR.](service-turns-conversation-into-draft-orders-dd76f2.md) | abridge |
| [Design the tool surface for a coding agent: which tools exist, what their schemas look like, and how results come back.](tool-surface-coding-agent-which-tools-eb8897.md) | anthropic |
| [How does an agent break a complex task into smaller subtasks](agent-break-complex-task-into-smaller-98db2a.md) | — |
| [How does an agent decide when to call a tool versus answer from its own knowledge?](agent-decide-call-tool-versus-answer-c4118e.md) | — |
| [How do you control cost when an agent can call tools repeatedly](control-cost-agent-can-call-tools-b96ce2.md) | — |
| [How do you decide what to store in memory versus what to discard](decide-store-memory-versus-discard-59521c.md) | — |
| [What decides when an agent stops and returns a final answer instead of calling another tool](decides-agent-stops-returns-final-answer-ecba24.md) | — |
| [What's the difference between a chatbot and an agent](difference-chatbot-agent-5e7e61.md) | — |
| [What's the difference between short-term and long-term memory in an agent](difference-short-term-long-term-memory-09386d.md) | — |
| [What's the difference between a single-step agent and a multi-step planning agent](difference-single-step-agent-multi-step-7df5a7.md) | — |
| [What's the difference between a workflow and an agent](difference-workflow-agent-1cbade.md) | — |
| [How do you handle a task where the plan needs to change mid-execution based on a tool's result](handle-task-where-plan-needs-change-fd667e.md) | — |
| [How do you handle untrusted content an agent encounters through a tool result](handle-untrusted-content-agent-encounters-tool-ec6582.md) | — |
| [What happens to your agent's cost and latency at 10x current usage](happens-agent-cost-latency-at-10x-f89281.md) | — |
| [Would you let an agent execute code automatically, or require a human approval step, and when](let-agent-execute-code-automatically-require-6daf7b.md) | — |
| [What makes an agent loop terminate correctly? How do you bound cost and steps?](makes-agent-loop-terminate-correctly-bound-278b4b.md) | — |
| [How would you monitor an agent in production to catch failures before users do](monitor-agent-production-catch-failures-before-e2ce57.md) | — |
| [When is a multi-agent system actually justified over a single well-designed agent](multi-agent-system-actually-justified-over-5f830d.md) | — |
| [How do multiple agents communicate and hand off work to each other](multiple-agents-communicate-hand-off-work-9e3181.md) | — |
| [What's the planner-executor pattern, and when do you need it](planner-executor-pattern-need-b59700.md) | — |
| [How do you prevent an agent from taking a destructive or irreversible action by mistake](prevent-agent-from-taking-destructive-irreversible-06d572.md) | — |
| [How do you prevent memory from growing unbounded across a long session](prevent-memory-from-growing-unbounded-across-769efd.md) | — |
| [How do you prevent multiple agents from producing conflicting or redundant results](prevent-multiple-agents-from-producing-conflicting-123186.md) | — |
| [Explain the ReAct pattern and what it solves over chain-of-thought alone.](react-pattern-solves-over-chain-thought-aa6f2c.md) | — |
| [How do you design retry logic that doesn't cause duplicate side effects, like sending an email twice](retry-logic-doesn-cause-duplicate-side-cb5c5f.md) | — |
| [How do you set limits so an agent doesn't run away with token spend](set-limits-so-agent-doesn-run-63d94c.md) | — |
| [When would you summarize past context instead of storing it in full](summarize-past-context-instead-storing-full-1a693b.md) | — |
| [How do you validate structured output from a model before acting on it](validate-structured-output-from-model-before-9d28c0.md) | — |
