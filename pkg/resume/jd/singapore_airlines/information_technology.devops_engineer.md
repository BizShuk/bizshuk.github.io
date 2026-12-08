---
company: "Singapore Airlines"
title: "Information Technology - DevOps Engineer"
department: "Information Technology"
role_type: ic
role_facing: internal
domain: cloud_platform
job_post_id: "61777344"
url: "https://careers.singaporeair.com/sia/job/Information-Technology-DevOps-Engineer/61777344/"
source: direct
posted: null
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: 2
education: bachelor_cs
score: 71
status: not_applied
status_updated: 2026-12-07
---

# Singapore Airlines - Information Technology - DevOps Engineer

[← 回到 Singapore Airlines 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `71 / 100`
>
> `結論`: 資深 IC, 分軌 `infra`. 硬性要求達標但有領域或工具缺口, 值得投, 需準備說法. 依 2026-12-07 規則評分: 履歷已列語言完整給分, 其他非硬性語言給 80%, Kubernetes 與 Terraform 只算部署使用. 命中: `Java`, `Python`, `AWS`, `K8s / Terraform (部署層)`, `Docker / Linux`, `CI/CD`. 主要缺口: 企業基礎設施工具; LLM / RAG / 代理系統的生產舉證只有個人專案; `Kubernetes` / `Terraform` 在基礎設施職缺是核心, 履歷只到部署使用, 沒有叢集擁有權或 IaC 模組設計.
>
> `符合的部分`:
>
> - `Working knowledge of Java and Node.js; strong problem-solving, communication, and collaboration.`: Change Healthcare 的 Java (Spring Boot, MVC, Batch, Data), 並自寫 EventBus 與 Spring Secret Manager 插件.
>
> - `Linux, Bash/shell, Python; API-based tooling integration.`: 履歷列有 Python (腳本與簡單功能測試); 敘事不寫成生產主力, 通用 Python 要求算命中.
>
> - `AWS, Docker, Kubernetes; familiarity with IAM, networking, secrets; OpenShift/ROSA a plus.`: AWS (EC2, S3, RDS, SQS, SNS), AWS Solutions Architect Associate (2018/08), Change Healthcare 的 AWS Lambda 框架.
>
> - `2–5 years in automation and CI/CD/cloud (Ansible or similar).`: Kubernetes (Istio) 與 Terraform 只到部署使用 (Droi, TSMC), 不主張叢集擁有權.
>
> - `Observability with Grafana, Prometheus/PromQL, and logs/traces.`: DataDog, Prometheus, Grafana, EFK, Jaeger 追蹤皆在履歷.
>
> - `OpenTelemetry, distributed tracing, SLOs; cloud/AI cost optimization.`: 履歷技能欄列有 on-call 與事故處理, SLO / SLA; ByteDance 設定 99.99% 可用性 SLO.
>
> - `Safe use of AI coding assistants; understanding of AISDLC, LLM risks, prompt injection, and least-privilege agents.`: AI Engineer (2026/06~) 的個人專案: 跨供應商 Agent SDK, 多個模型, 兩個語音代理原型 (屬個人專案, 非企業生產).
>
> `不符合的部分`:
>
> - 企業基礎設施工具 (OpenShift, VMware, Windows, Cisco, BGP, SQL Server, Oracle 擇要) 履歷沒有 (`工具`).
>
> - LLM / RAG / 代理系統的生產舉證只有個人專案 (`舉證`).
>
> - `Kubernetes` / `Terraform` 在基礎設施職缺是核心, 履歷只到部署使用, 沒有叢集擁有權或 IaC 模組設計 (`工具`).
>
> `投遞前必問`:
>
> - 日常是平台建置還是維運值班; Kubernetes 與 Terraform 是否要求叢集擁有權.


## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Singapore Airlines |
| 職稱 (Title) | Information Technology - DevOps Engineer |
| 部門 (Department) | Information Technology |
| 角色類型 (Role Type) | `ic` · `internal` · `cloud_platform` |
| 分軌 (Track) | `infra` (平台, 基礎設施, 可靠性或資料平台工程) |
| 地點 (Location) | Singapore |
| 職缺編號 (Job Post ID) | `61777344` |
| 原始連結 (Original Link) | <https://careers.singaporeair.com/sia/job/Information-Technology-DevOps-Engineer/61777344/> |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | `2 年以上` |
| 學歷要求 (Min Qualification) | 資訊相關學位 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 崗位職責 (Responsibilities)

- Enable secure, reliable delivery using GitLab CI/CD, Infrastructure as Code, and governed AI-assisted SDLC. Partner with Development, QA, CloudOps, InfoSec, and AI teams with human-in-the-loop for security and production changes.
- Standardize GitLab pipelines/templates; manage runners, protected branches/environments, promotions, approvals, and rollbacks.
- Automate cloud infra and app deployments with Terraform/Ansible; ensure reproducible environments and drift detection.
- Embed DevSecOps controls: SAST/DAST, SCA, secrets, container/IaC scans, and API auth checks with risk-based gates and tracked exceptions.
- Secure supply chain: curate dependencies and AI assets; enforce SBOMs, signing/provenance, least-privilege identities, and build-once/promote.
- Govern AISDLC and agents: approved MCP integrations, reusable prompts/skills, safe agent permissions, and auditable workflows; human review of AI output.
- Deliver AI workloads with versioned prompts/models/datasets, pipeline evaluations, rollout controls, and fallbacks.
- Operability and risk: metrics/logs/traces/dashboards, runbooks and incident response; track versions/EOL and plan upgrades or retirement.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求段:

- Degree in IT/Computer Science or related.
- 2–5 years in automation and CI/CD/cloud (Ansible or similar).
- Linux, Bash/shell, Python; API-based tooling integration.
- GitLab CI/CD hands-on (MRs, runners, troubleshooting, artifacts, controlled releases).
- AWS, Docker, Kubernetes; familiarity with IAM, networking, secrets; OpenShift/ROSA a plus.
- IaC/config management; quality gates; interpret SonarQube/security findings with AppSec.
- Observability with Grafana, Prometheus/PromQL, and logs/traces.
- Safe use of AI coding assistants; understanding of AISDLC, LLM risks, prompt injection, and least-privilege agents.
- Working knowledge of Java and Node.js; strong problem-solving, communication, and collaboration.

`加分要求 (Preferred)` — 原文加分段:

- RAG, evaluation pipelines, AI gateways, secure agent/MCP integrations; AI deployment/monitoring.
- OpenTelemetry, distributed tracing, SLOs; cloud/AI cost optimization.
- 2005

`其他條件 (Other)`:

- 地點: Singapore. 新加坡 PR 不需簽證或擔保.

## 我的對位敘事 (Positioning Angle)

先講與 JD 最貼近的事實: Change Healthcare 的 Java (Spring Boot, MVC, Batch, Data), 並自寫 EventBus 與 Spring Secret Manager 插件. 再講規模與可靠性: ByteDance 錢包資料層約 5M QPS, 99.99% SLO. 弱點要主動處理: 企業基礎設施工具 (OpenShift, VMware, Windows, Cisco, BGP, SQL Server, Oracle 擇要) 履歷沒有. 不宣稱履歷沒有的經驗.
