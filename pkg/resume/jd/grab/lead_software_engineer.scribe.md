---
company: "Grab"
title: "Lead Software Engineer, Scribe"
department: null
role_type: lead
role_facing: internal
domain: null
job_post_id: "744000161454200"
url: "https://jobs.smartrecruiters.com/Grab/744000161454200-lead-software-engineer-scribe"
source: direct
posted: "2026-11-13"
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: 7
education: bachelor_cs
score: 69
status: not_applied
status_updated: 2026-12-07
---

# Grab - Lead Software Engineer, Scribe

[← 回到 Grab 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `69 / 100`
>
> `結論`: Lead, 分軌 `business`. 硬性要求達標但有領域或工具缺口, 值得投, 需準備說法. 依 2026-12-07 規則評分: 履歷已列語言完整給分, 其他非硬性語言給 80%, Kubernetes 與 Terraform 只算部署使用. 命中: `Go`, `Python`, `AWS`, `K8s / Terraform (部署層)`, `訊息佇列`, `CI/CD`. 主要缺口: 具名資料平台工具; 履歷未列語言; LLM / RAG / 代理系統的生產舉證只有個人專案.
>
> `符合的部分`:
>
> - `Proficient in Go, or willing to learn it, with hands-on experience in Python or Scala.`: ByteDance 錢包資料層以 Go (Kitex / gRPC) 建置微服務.
>
> - `Experience owning cloud cost for a large data platform on AWS: attribution, retention, right-sizing and measured savings.(Optional) A big plus if you have:`: AWS (EC2, S3, RDS, SQS, SNS), AWS Solutions Architect Associate (2018/08), Change Healthcare 的 AWS Lambda 框架.
>
> - `Proficiency in CI/CD tools, Terraform and Kubernetes.`: Kubernetes (Istio) 與 Terraform 只到部署使用 (Droi, TSMC), 不主張叢集擁有權.
>
> - `Ingestion and Streaming: high-throughput Go gateway services, Kafka, Apache Flink.`: ByteDance 承載 Kafka / RocketMQ 訊息, 最高 100k QPS.
>
> - `Own operational excellence for a critical platform: on-call process, incident response, post-mortems, fire drills, SLA and data-loss monitoring.`: DataDog, Prometheus, Grafana, EFK, Jaeger 追蹤皆在履歷.
>
> - `Experience developing large-scale backend and streaming systems, with a good understanding of the trade-offs needed for high-load, low-latency systems while maintaining reliability and cost efficiency.`: 履歷技能欄列有 on-call 與事故處理, SLO / SLA; ByteDance 設定 99.99% 可用性 SLO.
>
> - `Minimum of 7 years of experience in Software Engineering, including experience as a technical lead or architect for a platform used by many teams.`: Change Healthcare 管 5 人並建立 code review 標準, 約 100 位面試; ByteDance Tech Lead; TSMC 擔任技術專案管理與 AI 平台架構.
>
> `不符合的部分`:
>
> - 具名資料平台工具 (Databricks, Snowflake, Spark, Flink, Airflow, dbt 擇要) 沒有生產舉證 (`工具`).
>
> - 履歷未列語言 (Scala / Rust / Kotlin / TypeScript 擇要), 依規則給 80% (`技能`).
>
> - LLM / RAG / 代理系統的生產舉證只有個人專案 (`舉證`).
>
> - 前端框架 (React / Angular / Vue) 近年沒有生產舉證 (React 為 Change Healthcare 時期) (`舉證`).
>
> `投遞前必問`:
>
> - 團隊目前的主要挑戰與第一年的交付期待.


## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Grab |
| 職稱 (Title) | Lead Software Engineer, Scribe |
| 部門 (Department) | 未載明 |
| 角色類型 (Role Type) | `lead` · `internal` · `null` |
| 分軌 (Track) | `business` (產品與應用開發) |
| 地點 (Location) | Singapore, , Singapore |
| 職缺編號 (Job Post ID) | `744000161454200` |
| 原始連結 (Original Link) | <https://jobs.smartrecruiters.com/Grab/744000161454200-lead-software-engineer-scribe> |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | `7 年以上` |
| 學歷要求 (Min Qualification) | 資訊相關學位 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 崗位職責 (Responsibilities)

- Get to Know the Team
- Clickstream Intelligence Platform (Scribe) is Grab's in-house app instrumentation and insights platform. It captures and processes user clickstream activity across all Grab apps at petabyte scale, and powers observability, experimentation, real-time personalisation and business analytics. Through Project MEGA, Scribe has moved from a passive event transport layer to a platform that enforces typed, validated event sc…
- We are looking for a Lead Software Engineer for the Scribe backend team with breadth across the following technical stacks:
- Web Portal: React.js and Golang backend.
- Ingestion and Streaming: high-throughput Go gateway services, Kafka, Apache Flink.
- Data Processing / Storage: Apache Spark, Trino, StarRocks, Hive, Iceberg / Delta Lake on AWS.
- Applied AI: LLM agents for code migration and spec generation, MCP servers, Python backend.You will set the technical direction for the platform, own its architecture, cost and reliability, and mentor a team of senior engineers and interns. You will report to the Engineering Manager in Singapore and work onsite at Grab's Singapore office (One-North).
- Own the architecture and roadmap of Scribe's backend: ingestion gateway, event-lifecycle services (specs, ownership, versioning, deprecation), streaming and data-lake pipelines, and the APIs behind the Scribe Portal and Scribe MCP.
- Lead Project MEGA to completion as business-as-usual: typed specs, producer-side validation, CI guardrails, and agent-driven migration of legacy events across Grab's Tech Families.
- Design and deliver the governed clickstream data layer and event vocabulary that power funnel analytics and user-understanding use cases.
- Run the platform cost programme: event lineage, automated deprecation, retention policy, gateway right-sizing and legacy stream retirement, with clear chargeback to producing teams.
- Write RFCs, drive cross-team technical decisions to closure, and represent Scribe in architecture and operational-excellence reviews.
- Own operational excellence for a critical platform: on-call process, incident response, post-mortems, fire drills, SLA and data-loss monitoring.
- Lead an engineering team with diverse technical stacks and grow the next technical leads.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求段:

- Software Engineering, Computer Science, or related undergraduate degree.
- Minimum of 7 years of experience in Software Engineering, including experience as a technical lead or architect for a platform used by many teams.
- Proficient in Go, or willing to learn it, with hands-on experience in Python or Scala.
- Experience developing large-scale backend and streaming systems, with a good understanding of the trade-offs needed for high-load, low-latency systems while maintaining reliability and cost efficiency.
- Experience defining and enforcing data contracts or schemas across many producer teams, including versioning, migration and deprecation.
- Experience owning cloud cost for a large data platform on AWS: attribution, retention, right-sizing and measured savings.(Optional) A big plus if you have:
- Experience with Apache Flink (real-time processing) and Apache Spark (batch processing), and table formats such as Iceberg or Delta Lake.
- Experience applying LLM agents to engineering workflows (code migration, MCP servers, evals and guardrails).
- Experience with mobile analytics instrumentation or clickstream analytics platforms.
- Proficiency in CI/CD tools, Terraform and Kubernetes.

`加分要求 (Preferred)` — 原文加分段:

- 原文沒有獨立的加分項.

`其他條件 (Other)`:

- 地點: Singapore, , Singapore. 新加坡 PR 不需簽證或擔保.

## 我的對位敘事 (Positioning Angle)

先講與 JD 最貼近的事實: ByteDance 錢包資料層以 Go (Kitex / gRPC) 建置微服務. 再講規模與可靠性: ByteDance 錢包資料層約 5M QPS, 99.99% SLO. 弱點要主動處理: 具名資料平台工具 (Databricks, Snowflake, Spark, Flink, Airflow, dbt 擇要) 沒有生產舉證. 不宣稱履歷沒有的經驗.
