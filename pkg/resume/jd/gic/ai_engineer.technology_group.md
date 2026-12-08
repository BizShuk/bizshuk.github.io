---
company: "GIC"
title: "AVP/VP, AI Engineer"
department: "Technology Group"
role_type: ic
role_facing: internal
domain: data_ai
job_post_id: "1366118166"
url: "https://careers.gic.com.sg/job/Singapore-AVPVP%2C-AI-Engineer%2C-Technology-Group/1366118166/"
source: direct
posted: null
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: 8
education: null
score: 69
status: not_applied
status_updated: 2026-12-07
---

# GIC - AVP/VP, AI Engineer

[← 回到 GIC 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `69 / 100`
>
> `結論`: 資深 IC, 分軌 `business`. 硬性要求達標但有領域或工具缺口, 值得投, 需準備說法. 依 2026-12-07 規則評分: 履歷已列語言完整給分, 其他非硬性語言給 80%, Kubernetes 與 Terraform 只算部署使用. 命中: `Python`, `AWS`, `K8s / Terraform (部署層)`, `Docker / Linux`, `訊息佇列`, `資料庫`. 主要缺口: 具名代理框架; `FastAPI` / `Django` 為具名框架, 履歷 Python 只到腳本與簡單測試; `Temporal` 工作流引擎, 履歷沒有, 不得宣稱.
>
> `符合的部分`:
>
> - `Python mastery — building production-grade services (FastAPI / gRPC), shared libraries, and SDKs`: 履歷列有 Python (腳本與簡單功能測試); 敘事不寫成生產主力, 通用 Python 要求算命中.
>
> - `Cloud platform experience (AWS preferred) — EKS, Bedrock, SageMaker, Lambda, SQS/SNS, DynamoDB, ElastiCache`: AWS (EC2, S3, RDS, SQS, SNS), AWS Solutions Architect Associate (2018/08), Change Healthcare 的 AWS Lambda 框架.
>
> - `Comfort with containers, orchestration, and IaC (Docker, Kubernetes/EKS, Terraform/CDK) and CI/CD pipelines (GitHub Actions, ArgoCD)`: Kubernetes (Istio) 與 Terraform 只到部署使用 (Droi, TSMC), 不主張叢集擁有權.
>
> - `Experience with AI observability and evaluation tools (Arize, Langfuse, OpenTelemetry)`: DataDog, Prometheus, Grafana, EFK, Jaeger 追蹤皆在履歷.
>
> - `Build for resilience from day one — embed reliability patterns like circuit breakers, retries with jitter, dead-letter queues, idempotent operations, and chaos-testable interfaces`: 履歷技能欄列有 on-call 與事故處理, SLO / SLA; ByteDance 設定 99.99% 可用性 SLO.
>
> - `Deep distributed-systems expertise — hands-on experience with state management, consistency, fault tolerance, and concurrency`: ByteDance 錢包資料層, 全球約 5M QPS / 單資料中心約 2M QPS, 跨資料中心備援與資料遷移.
>
> - `System design leadership — producing architecture decisions, API contracts, and technical specs that withstand scrutiny`: Change Healthcare 管 5 人並建立 code review 標準, 約 100 位面試; ByteDance Tech Lead; TSMC 擔任技術專案管理與 AI 平台架構.
>
> `不符合的部分`:
>
> - 具名代理框架 (LangGraph, AutoGen 等) 沒有實作舉證 (`工具`).
>
> - `FastAPI` / `Django` 為具名框架, 履歷 Python 只到腳本與簡單測試 (`工具`).
>
> - `Temporal` 工作流引擎, 履歷沒有, 不得宣稱 (`工具`).
>
> - LLM / RAG / 代理系統的生產舉證只有個人專案 (`舉證`).
>
> `投遞前必問`:
>
> - 團隊位於哪個 group, 與投資團隊的互動方式.


## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | GIC |
| 職稱 (Title) | AVP/VP, AI Engineer |
| 部門 (Department) | Technology Group |
| 角色類型 (Role Type) | `ic` · `internal` · `data_ai` |
| 分軌 (Track) | `business` (產品與應用開發) |
| 地點 (Location) | Singapore |
| 職缺編號 (Job Post ID) | `1366118166` |
| 原始連結 (Original Link) | <https://careers.gic.com.sg/job/Singapore-AVPVP%2C-AI-Engineer%2C-Technology-Group/1366118166/> |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | `8 年以上` |
| 學歷要求 (Min Qualification) | 未載明 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 崗位職責 (Responsibilities)

- As a Senior AI Engineer on the core platform team, you will be the technical anchor for the most complex problems in the stack — how agents run, scale, fail, recover, and compose in production. You will own the architecture and technical direction of the agent runtime, orchestrating multi-step workflows, managing durable state, scaling agent workloads, and connecting agents to tools, data, and other agents.
- You will make pragmatic technology choices — knowing when to adopt a framework, when to extend one, and when to build an abstraction layer that keeps the team from getting locked in. You are a platform engineer who enables dozens of teams to run hundreds of agents reliably, securely, and at enterprise scale.
- Own the agent runtime architecture — design and evolve the execution layer, including lifecycle management, workflow orchestration, durable execution (Temporal), state checkpointing, and compute scheduling
- Scale agentic workflows in production — solve the hard problems of running agents at scale: long-running workflows, parallelism, delegation, backpressure, rate limiting, and graceful degradation under load
- Drive technical direction across the platform — lead architecture decisions for distributed-systems concerns such as state management, event-driven communication, context engineering, multi-agent coordination, and protocol selection (MCP, A2A)
- Build for resilience from day one — embed reliability patterns like circuit breakers, retries with jitter, dead-letter queues, idempotent operations, and chaos-testable interfaces
- Shape the agent framework strategy — evaluate, adopt, and extend frameworks (LangGraph, CrewAI, OpenAI Agents SDK, Semantic Kernel) with clear trade-offs
- Architect the memory and state layer — design boundaries between runtime state and durable agent memory to ensure agents can remember, resume, and improve across sessions
- Harden the platform as we build it — embed production-readiness from the first sprint: structured logging, distributed tracing, health checks, deployment safety, and operational runbooks
- Mentor and raise the engineering bar — set technical standards for code review, system design, testing strategy, and documentation; make the team better through reviews and pairing
- You will design and evolve the agent runtime — the execution layer that orchestrates multi-step workflows, manages durable state, scales workloads, and connects agents to tools and other agents. You will work across all platform capabilities (gateway, IAM, memory, observability) because the runtime touches all of them.
- Lead architecture and technical direction for the agent runtime and related distributed systems.
- Operate agentic workflows at scale, ensuring reliability, fault tolerance, and performance under tight latency budgets.
- Collaborate with SRE and platform teams to embed resilience and observability patterns.
- Evaluate and extend agent frameworks and build abstraction layers for portability and stability.
- Design the memory and state layers for long-term agent learning and continuity.
- Contribute to the early-stage buildout of a new AI platform, embedding production-readiness from day one.
- Mentor engineers and uphold high standards for design, testing, and documentation.
- Flexibility at GIC

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求段:

- 8+ years in software or platform engineering, with at least 3 years building or operating AI/ML infrastructure or agentic systems at scale
- Deep distributed-systems expertise — hands-on experience with state management, consistency, fault tolerance, and concurrency
- Production agentic systems experience — operating multi-step workflows or autonomous systems with non-deterministic behaviour and complex failure modes
- Durable execution mastery — experience with workflow engines (Temporal preferred, Step Functions, Inngest, or equivalent)
- Python mastery — building production-grade services (FastAPI / gRPC), shared libraries, and SDKs
- Agent framework depth — hands-on experience with LangGraph, CrewAI, Autogen, Semantic Kernel, or OpenAI Agents SDK
- LLM integration at scale — experience with model routing, fallback strategies, structured output parsing, streaming, and provider failover
- System design leadership — producing architecture decisions, API contracts, and technical specs that withstand scrutiny
- Comfort with containers, orchestration, and IaC (Docker, Kubernetes/EKS, Terraform/CDK) and CI/CD pipelines (GitHub Actions, ArgoCD)
- Cloud platform experience (AWS preferred) — EKS, Bedrock, SageMaker, Lambda, SQS/SNS, DynamoDB, ElastiCache
- Experience designing or operating MCP server fleets or registries at scale
- Background in agentic memory systems and context engineering
- Experience building multi-agent systems and understanding their failure modes
- Depth in event-driven architectures — event sourcing, CQRS, message brokers (Kafka, SQS/SNS, Redis Streams)
- Track record of framework evaluation and migration
- Experience with AI observability and evaluation tools (Arize, Langfuse, OpenTelemetry)
- Contributions to open-source AI/ML infrastructure or frameworks
- Scale-first thinker — design for hundreds of agents from day one
- Pragmatic architect — make technology bets with clear trade-offs
- Operationally minded — design for failure and recovery
- Strong communicator — explain complex trade-offs clearly
- Force multiplier — mentor and elevate the team
- Builder at heart — thrive in early-stage environments defining foundational architecture

`加分要求 (Preferred)` — 原文加分段:

- 原文沒有獨立的加分項.

`其他條件 (Other)`:

- 地點: Singapore. 新加坡 PR 不需簽證或擔保.

## 我的對位敘事 (Positioning Angle)

先講與 JD 最貼近的事實: 履歷列有 Python (腳本與簡單功能測試); 敘事不寫成生產主力, 通用 Python 要求算命中. 再講規模與可靠性: ByteDance 錢包資料層約 5M QPS, 99.99% SLO. 弱點要主動處理: 具名代理框架 (LangGraph, AutoGen 等) 沒有實作舉證. 不宣稱履歷沒有的經驗.
