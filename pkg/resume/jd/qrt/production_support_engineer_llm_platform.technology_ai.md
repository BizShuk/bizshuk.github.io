---
company: "Qube Research & Technologies"
title: "Production Support Engineer — LLM Platform"
department: "Technology-AI"
role_type: ic
role_facing: internal
domain: data_ai
job_post_id: "8886941002"
url: "https://job-boards.greenhouse.io/quberesearchandtechnologies/jobs/8886941002"
source: greenhouse
posted: null
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: null
education: bachelor_cs
score: 68
status: not_applied
status_updated: 2026-12-07
---
# QRT - Production Support Engineer — LLM Platform

[← 回到 Qube Research & Technologies 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `68 / 100`
>
> `結論`: QRT 新加坡 Technology-AI 的 Production Support Engineer — LLM Platform (2026-10 發佈): 為 LLM gateway 平台提供 L1 / L2 支援, 監控並維護底層基礎設施, 排查模型後端與供應商整合 (延遲, 吞吐, 錯誤率, 容量), 處理模型可用性事故 (供應商不穩, 連線重置, 逾時), 支援其上的工具層 (開發者工作區, 程式碼助理, API 用戶端), 發佈與變更管理, 建置監控與診斷自動化, 維護 runbook. 沒有年資數字. 要求 production support / SRE / platform ops 經驗, Linux 與 Windows 管理, Python / Bash / PowerShell 腳本, PostgreSQL / SQL Server, 可觀測性, API 服務除錯, LLM 概念, AWS (Bedrock), 容器與 K8s. 履歷的 SRE, 可觀測性, API 服務除錯, 近期 LLM 與 agent 實作, 資料庫與 AWS 都對得上. 分軌: `infra`.
>
> `符合的部分`:
>
> - `Experience in a production support, SRE or platform operations role ... strong ownership of issue resolution end to end`: SRE 與 on-call, 事故根因追查.
> - `Proficiency scripting and automating in Python, Bash`: 通用 Python 與 Bash 算命中.
> - `Solid experience with relational databases such as PostgreSQL`: PostgreSQL, MySQL 與 SQL 調校.
> - `Practical understanding of monitoring and observability: metrics, logs, traces, dashboards, alerting`: Prometheus, Grafana, EFK, Jaeger.
> - `Comfortable debugging distributed, API-driven services: HTTP status, timeouts, retries, connection resets, rate limiting`: 重試造成鎖競爭事故, 高流量 API 服務.
> - `Familiarity with LLM concepts and hosting environments — inference APIs, model gateways/proxies`: 自建 Agent SDK 多供應商單一介面 (等同閘道概念), 多模型使用.
> - `Exposure to public cloud, ideally AWS, and containerised or Kubernetes-based workloads`: AWS, Kubernetes (部署使用).
> - Beneficial 的 `Grafana, Prometheus`, `CI/CD, Terraform, Ansible`: 皆有.
>
> `不符合的部分`:
>
> - `Strong Linux and Windows system administration skills`: Linux 有, Windows 管理沒有.
> - Beneficial 的 `AI coding assistants (Claude Code, OpenCode)` 平台支援: 有使用, 無平台支援經驗.
> - `Awareness of data-sensitivity and access-control considerations when routing workloads to third-party model providers`: 有資料合規經驗 (資料駐留), 但無 LLM 路由場景.
> - `AWS Bedrock`, SQL Server: 沒有.
>
> `投遞前必問`:
>
> - 此角色 L1 / L2 支援比例與輪值.
> - Windows 管理在日常中的比重.
> - LLM 閘道目前的流量與成熟度.
> - 新加坡薪幅與獎金 (JD 未揭露).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Qube Research & Technologies (全球量化與系統化投資管理公司) |
| 職稱 (Title) | Production Support Engineer — LLM Platform |
| 部門 (Department) | Technology-AI |
| 角色類型 (Role Type) | `ic` · `internal` · `data_ai` |
| 分軌 (Track) | `infra` (LLM 閘道平台的 L1/L2 支援, 監控, 自動化) |
| 地點 (Location) | 新加坡 (Singapore) |
| 職缺編號 (Job Post ID) | Greenhouse `8886941002` |
| 原始連結 (Original Link) | [QRT careers (Greenhouse)](https://job-boards.greenhouse.io/quberesearchandtechnologies/jobs/8886941002) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未載明 |
| 學歷要求 (Min Qualification) | Bachelor’s degree in Computer Science or related (JD 或同類職缺一般條件) |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

Greenhouse 首次發佈 2026-10-13. 團隊支援公司內部 LLM gateway 與其上的開發者工具, 需在模型供應商不穩時快速判斷根因.

## 崗位職責 (Responsibilities)

- Provide first- and second-line support for LLM gateway platform, investigating and resolving issues raised by engineering and business users across the firm
- Monitor and maintain the platform's underlying infrastructure to ensure availability, stability and predictable performance under rapidly growing load
- Support and troubleshoot model-serving backends and provider integrations, model providers, covering latency, throughput, error-rate and capacity issues
- Triage incidents affecting model availability — provider instability, connection resets, timeouts, regional slowness — determine whether the cause is platform-side or upstream, and drive to resolution with vendors where required
- Support the tooling layer built on top of LLM gateway: integrations, developer workspaces (e.g. Coder), coding assistants and API clients, including diagnosing issues introduced by upstream vendor releases running against a gateway-fronted API
- Coordinate with platform engineering, cloud infrastructure and end-user teams to resolve incidents and minimise disruption
- Support release management and change processes to keep production stable, including staged rollouts, non-prod validation and rollback
- Build tooling and automation to improve monitoring, diagnostics and operational visibility, and to reduce repetitive manual work
- Contribute to the design and implementation of monitoring, dashboards and alerting — for example extending Grafana dashboards covering TTFT, TPOT, percentile latency and failure-rate reporting
- Own and improve operational documentation, runbooks and user-facing status communication

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文:

- Experience in a production support, SRE or platform operations role within a fast-paced environment, with strong ownership of issue resolution end to end
- Strong Linux and Windows system administration skills
- Proficiency scripting and automating in Python, Bash and/or PowerShell
- Solid experience with relational databases such as PostgreSQL or SQL Server, including writing queries for investigation and supporting routine operational processes
- Practical understanding of monitoring and observability: metrics, logs, traces, dashboards and alerting, and the ability to analyse system data to distinguish a platform-wide problem from a localised one
- Comfortable debugging distributed, API-driven services: HTTP status and error semantics, timeouts, retries, connection resets, rate limiting, caching and latency percentiles
- Familiarity with large language model concepts and hosting environments — inference APIs, model gateways/proxies, prompt and context handling, token accounting, streaming responses, prompt caching
- Exposure to public cloud, ideally AWS (Bedrock, networking, IAM, logging/metrics), and to containerised or Kubernetes-based workloads
- Ability to communicate clearly with both engineers and non-technical users, and to manage expectations of senior stakeholders during live incidents
- Awareness of data-sensitivity and access-control considerations when routing workloads to third-party model providers

`加分要求 (Preferred)` — 原文:

- Experience supporting developer tooling and AI coding assistants (e.g. Claude Code, OpenCode) or IDE/workspace platforms
- Experience with Grafana, Prometheus or equivalent observability stacks, including building dashboards and alert rules
- Experience with CI/CD and infrastructure-as-code (Terraform, Ansible, or similar)
- Experience operating multi-region services and troubleshooting region-specific performance issues (e.g. APAC latency)
- Experience acting as the operational interface to third-party vendors and cloud providers during degradations

`其他條件 (Other)`:

- `source` 寫 `greenhouse`, 2026-12-07 以 Greenhouse board API (`quberesearchandtechnologies`) 抓取, 當日仍列於職缺清單.
- 地點含新加坡: 新加坡 (Singapore).

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| Windows 系統管理 | 技能 | 沒有; 若面試問再補基礎 | 不必補 |
| Bedrock / SQL Server | 工具 | 沒有; 一般 AWS 與 PostgreSQL 可類比 | 1 個月 |
| LLM 平台營運實績 | 舉證 | 以 Agent SDK 作品展示 | 2-3 週 |

`缺了會怎樣`: 履歷篩選風險低; 角色偏支援, 職級可能低於履歷.

`怎麼補`: 最高槓桿動作: 準備 Agent SDK 作品與一則 API 服務事故根因案例, 並問清楚 level.

`值不值得轉向`: 值得投. SRE 與 AI 工程兩條線同時貼合, 但需確認職級.

## 我的對位敘事 (Positioning Angle)

主軸走 `SRE, 事故根因, 可觀測性, API 服務除錯, Agent SDK (多供應商單一介面)`. Kubernetes 與 Terraform 只算部署使用. Python 只說用在自動化與功能測試, 主力是 Go 與 Java, 不可主張 Python 生產開發. AI 經驗寫成自主專案.
