---
company: "TikTok"
title: "AIOps Development Engineer"
department: "R&D"
role_type: ic
role_facing: internal
domain: null
job_post_id: "A192635"
url: "https://lifeattiktok.com/search/7675680927230314805"
source: direct
posted: null
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: 3
education: bachelor_cs
score: 54
status: not_applied
status_updated: 2026-12-10
---
# TikTok - AIOps Development Engineer

[← 回到 TikTok 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `54 / 100`
>
> `結論`: TikTok AIOps 開發 (Sydney), 以事故與告警自動化結合 LLM, 履歷有 on-call 與事故經驗, 但 LLM 與 AIOps 平台實作缺. 職級偏 Mid, 低於履歷資歷 (12+ 年), 屬往下走的位子, 薪酬錨點也會偏低. 有結構性缺口, 見缺口分析, 投遞前要評估值不值得.
>
> `符合的部分`:
>
> - `分散式系統與高流量`: ByteDance 錢包資料層: 全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO, 2x 負載測試.
> - `可靠度與事故處理`: 約 3.5 年 on-call, 99.99% SLO, Redis 單分片事故與連鎖故障, DB 鎖競爭事故追查.
> - `災備與資料遷移`: 跨資料中心災備框架 (binlog, RPO ≤1 分鐘, RTO 5 分鐘), 約 25 天線上零停機用戶級資料遷移.
> - `AWS`: AWS Solutions Architect Associate (2018), Change Healthcare 的 AWS 專案 (S3, Lambda, SQS, SNS, RDS) 與自寫 Lambda 框架.
> - `資料庫與快取`: MySQL / PostgreSQL / Redis / MongoDB / DynamoDB 實戰, 分片 (多以 user id), SQL 調校與索引設計.
>
> `不符合的部分`:
>
> - `網路工程 (BGP, 光網路, 交換)`: 履歷沒有網路設備, 路由協定或光傳輸經驗.
> - `資安專業 (偵測, 事件應變, 滲透, IAM)`: 履歷沒有資安本業, 只有 JWT, KMS, Fortify 修復等應用層安全處理.
> - `GCP`: 履歷沒有 GCP 使用或認證, 只有 AWS Solutions Architect Associate.
> - `Azure 雲端`: 履歷只有 Azure DevOps 流水線, 沒有 Azure 雲端服務實作.
> - `LLM 應用 (RAG, 評測, 微調)`: 個人專案用過 MCP 與 Google GenAI ADK, 沒有 RAG, 向量搜尋或 Agent 評測的生產經驗.
>
> `風險與紅旗`:
>
> - 澳洲工作權: 使用者是新加坡 PR, 不具澳洲工作權, 在澳洲工作需要雇主擔保簽證 (見 [job-sources/australia.md](../../job-sources/australia.md)).
> - 職級低於履歷資歷, 面談可能被認為 overqualified.
>
> `投遞前必問`:
>
> - 簽證擔保意願與時程 (使用者是新加坡 PR, 無澳洲工作權).
> - 薪帶原文未公開, 投遞前要問範圍 (不主動提供期望或現職薪資).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | TikTok |
| 職稱 (Title) | AIOps Development Engineer |
| 部門 (Department) | R&D |
| 角色類型 (Role Type) | `ic` · `internal` · `null` |
| 分軌 (Track) | `backend` |
| 職級 (Level) | Mid |
| 地點 (Location) | Sydney, Australia |
| 職缺編號 (Job Post ID) | `A192635` |
| 原始連結 (Original Link) | [官方職缺頁](https://lifeattiktok.com/search/7675680927230314805) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 3+ 年 (原文) |
| 學歷要求 (Min Qualification) | 原文提及學位 (見任職要求) |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 未標示 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

原文未另分節描述團隊.

## 崗位職責 (Responsibilities)

- The Security Engineering team designs, builds and operates ByteDance's global security infrastructure, platforms and services. We build scalable systems and tools that support security operations across all of the company's products. Our reliable, high-performance security solutions protect our global platforms and make the business more resilient.
- Solve operations and quality problems with software engineering. Build automated reliability platforms and tools, including observability, release management, disaster recovery, service lifecycle management and service quality management, and keep improving their efficiency and quality.
- Own the quality, stability and efficiency of hyperscale security infrastructure services that run across multiple data centers, regions and cloud providers. Make sure product SLAs and SLOs are met.
- Drive AIOps initiatives. Turn high-frequency operational workflows into standardized processes and agent skills and context. Help build intelligent diagnosis, automated health checks and periodic reporting, and bring more AI into how we run operations.
- Take part in the on-call rotation. Handle production alerts and complex incidents, lead incident response, root cause analysis and postmortems, and keep reducing MTTA and MTTR.
- Work with development, network and data center teams to deliver operational projects for security products, such as new region launches, cluster scaling and migration, and data center decommissioning.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求區:

- Bachelor's degree or higher in Computer Science or a related field. Fluent English for daily work. The team is spread across several regions, works across time zones every day and writes its documentation in English.
- 3+ years of SRE or QA experience. Solid Linux fundamentals and a deep understanding of network protocols and services (TCP/IP, HTTP, DNS, NAT), plus working knowledge of routing and switching. Able to troubleshoot complex system and network issues on your own.
- Proficient in at least one programming language (Go preferred), with the ability to write maintainable, testable, production-grade code. Familiar with Shell, Git, code review and CI/CD. Real software development experience, including projects you owned end to end: design, coding, testing, deployment and maintenance.
- Deep understanding of cloud-native architecture and container technologies. Hands-on experience operating or troubleshooting Kubernetes, and familiarity with its ecosystem (Helm, Argo CD, Operators). Multi-cloud experience (e.g., AWS, GCP, Azure).
- Understand how common infrastructure components work and how to run them: load balancers, Nginx, Ansible, Prometheus, Grafana, MySQL, Redis, PostgreSQL, etcd and message queues.
- Strong grasp of SRE and QA methods: SLOs and error budgets, capacity planning, change management, postmortems, test automation and shift-left quality. Familiar with infrastructure as code, chaos engineering or disaster recovery drills.
- Strong sense of ownership and good at communicating across teams, and comfortable with mainstream AI-assisted development tools, with hands-on experience in AI coding, AI testing or AIOps.

`加分要求 (Preferred)` — 原文加分區:

- Background in security or risk control, with knowledge of at least one of: key management, identity and authentication, WAF/DDoS mitigation, network isolation.
- Experience building an ops platform or tool from scratch, such as a deployment system, diagnostic platform, change management platform or observability platform.
- Hands-on experience using LLM agents, RAG or AIOps in operations.
- Experience running global multi-region infrastructure and working with teams across time zones.
- Full-stack development experience.

`其他條件 (Other)`:

- 地點 / 出勤: Sydney, Australia.
- 2026-12-10 由 官方職缺頁 / 公開職缺 API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由規則式評分起算, 再依人工讀原文調整.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 網路工程 (BGP, 光網路, 交換) | 領域 | 網路基礎課與實驗環境 | 6-12 個月 |
| 資安專業 (偵測, 事件應變, 滲透, IAM) | 領域 | 補資安基礎與一個偵測專案 | 6-12 個月 |
| GCP | 技能 | 做一個 GCP 上的小專案並考 ACE / Professional | 2-3 個月 |
| Azure 雲端 | 技能 | 補 Azure 基礎與一個部署專案 | 1-2 個月 |
| LLM 應用 (RAG, 評測, 微調) | 技能 | 做一個含 RAG 與評測的專案 | 2-4 個月 |

`缺了會怎樣`: 後端工程職缺, 主軸與履歷的 Go / Java 後端, 高流量與分散式系統同向. 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 維持 Go / Java 後端主線, 補該公司領域知識; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 視簽證與意願而定, 非主投.

## 我的對位敘事 (Positioning Angle)

主軸走 `分散式系統與高流量 + 可靠度與事故處理 + 災備與資料遷移`. 不可主張: GCP 經驗或認證; RAG, 向量搜尋, Agent 評測或模型訓練經驗; Kubernetes / Terraform 平台擁有權 (只有部署層). 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
