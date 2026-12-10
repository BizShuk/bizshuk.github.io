---
company: "Xero"
title: "Search Engineer"
department: "Engineering"
role_type: ic
role_facing: internal
domain: data_ai
job_post_id: "9eef7111-d180-4e9e-a3df-f5f36f8b61f8"
url: "https://jobs.ashbyhq.com/xero/9eef7111-d180-4e9e-a3df-f5f36f8b61f8"
source: ashby
posted: 2026-10-08
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: null
education: null
score: 54
status: not_applied
status_updated: 2026-12-10
---
# Xero - Search Engineer

[← 回到 Xero 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `54 / 100`
>
> `結論`: 資料工程 / 資料平台職缺, 履歷偏 OLTP 資料層, 沒有 Spark / Airflow / dbt 這類分析型資料平台實作. 職級偏 Mid, 低於履歷資歷 (12+ 年), 屬往下走的位子, 薪酬錨點也會偏低. 有結構性缺口, 見缺口分析, 投遞前要評估值不值得.
>
> `符合的部分`:
>
> - `分散式系統與高流量`: ByteDance 錢包資料層: 全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO, 2x 負載測試.
> - `可靠度與事故處理`: 約 3.5 年 on-call, 99.99% SLO, Redis 單分片事故與連鎖故障, DB 鎖競爭事故追查.
> - `部署工具鏈 (deploy-only)`: Docker, Kubernetes (Istio), Terraform, Argo CD GitOps 用於部署與 CI/CD, 不是平台擁有者.
> - `可觀測性`: DataDog / Prometheus / Grafana / EFK / Jaeger 實戰, 端到端監控 service, DB, binlog, MQ.
>
> `不符合的部分`:
>
> - `資安專業 (偵測, 事件應變, 滲透, IAM)`: 履歷沒有資安本業, 只有 JWT, KMS, Fortify 修復等應用層安全處理.
> - `LLM 應用 (RAG, 評測, 微調)`: 個人專案用過 MCP 與 Google GenAI ADK, 沒有 RAG, 向量搜尋或 Agent 評測的生產經驗.
>
> `風險與紅旗`:
>
> - 澳洲工作權: 使用者是新加坡 PR, 不具澳洲工作權, 在澳洲工作需要雇主擔保簽證 (見 [job-sources/australia.md](../../job-sources/australia.md)).
> - 出勤安排 (原文): `This is a permanent, remote-first role across Melbourne, New South Wales and New Zealand, so you can work from wherever you’re based. We get together in Melbourne roughly every six...`
> - 職級低於履歷資歷, 面談可能被認為 overqualified.
> - 刊登日 2026-10-08 已超過 60 天, 但官方頁面抓取當日 (2026-12-10) 仍列出; 投遞前要確認仍開放.
>
> `投遞前必問`:
>
> - 簽證擔保意願與時程 (使用者是新加坡 PR, 無澳洲工作權).
> - 薪帶原文未公開, 投遞前要問範圍 (不主動提供期望或現職薪資).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Xero |
| 職稱 (Title) | Search Engineer |
| 部門 (Department) | Engineering |
| 角色類型 (Role Type) | `ic` · `internal` · `data_ai` |
| 分軌 (Track) | `data` |
| 職級 (Level) | Mid |
| 地點 (Location) | Melbourne / Sydney / Canberra / Brisbane, Australia |
| 職缺編號 (Job Post ID) | `9eef7111-d180-4e9e-a3df-f5f36f8b61f8` |
| 原始連結 (Original Link) | [Ashby](https://jobs.ashbyhq.com/xero/9eef7111-d180-4e9e-a3df-f5f36f8b61f8) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未寫明年資 |
| 學歷要求 (Min Qualification) | 未另寫學位門檻 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 2026-10-08 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

Engineer, Search

## 崗位職責 (Responsibilities)

- As an Engineer on our Search team, you’ll own the infrastructure, CI/CD and data pipelines that keep one of the largest search clusters in the southern hemisphere healthy and growing. You’ll design and run the infrastructure automation and Terraform that underpin the cluster, build pipelines that move and index data at scale, and keep the platform fast, resilient and cost effective as demand grows. You’ll Go Bold by leading design decisions on scaling, reliability and capacity for a system holding hundreds of terabytes.
- In your first 90 days, you’ll get up to speed on the cluster, the team and our platform rebuild, then start reviewing pull requests and making your first meaningful changes. Within 12 months, you’ll Go Further by owning a major project, contributing across both search and generalist work, and helping to shape how the team works.

`The team & how they connect`:

- Our Search team looks after one of the largest search clusters in the southern hemisphere, indexing more than 50 million documents a day, for around 200,000 daily active users at 99.9% uptime. We’re rebuilding and expanding the platform for Xero’s next stage of growth, working closely with the streaming data team, our product manager and Catalyst to plan and release changes safely. We’re remote-first across Melbourne, New South Wales and New Zealand, and we get together in Melbourne roughly every six months.

`The team is currently working on`:

- Tech stack: Github Actions and Terraform for infrastructure as code, with large-scale data pipelines feeding our search indexes.
- Current project: Rebuilding and expanding the search platform, including ingestion for our new platform alongside the streaming data team.
- Current project: Keeping the cluster highly available, owning monitoring, alerting and incident response to protect our 99.9% uptime.
- Future project: Owning and shaping a major platform project within your first year, spanning both search and generalist work.

`Where and how you can work`:

- This is a permanent, remote-first role across Melbourne, New South Wales and New Zealand, so you can work from wherever you’re based. We get together in Melbourne roughly every six months, giving you time to connect with the team in person.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求區:

- You bring your experience running production infrastructure in the cloud, with hands-on skills in Github Actions and Terraform.
- You’ve designed and operated infrastructure pipelines that support complex platform scale environments and know how to keep them reliable under heavy demand.
- Solid software engineering skills and a high-quality mindset sit at the heart of how you work.
- Search or information retrieval experience, or a clear path to applying it, will help you hit the ground running.
- You communicate clearly, work well across remote teams and can explain trade-offs to people outside engineering.
- Apply even if your experience isn’t a perfect match! At Xero, we hire based on your skills, passion, and the unique perspective you can bring to enhance our culture and team.

`其他條件 (Other)`:

- 地點 / 出勤: Melbourne / Sydney / Canberra / Brisbane, Australia. 原文: `This is a permanent, remote-first role across Melbourne, New South Wales and New Zealand, so you can work from wherever you’re based. We get together in Melbourne roughly every six...`
- 2026-12-10 由 Ashby 公開 posting API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由履歷對照原文的規則式評分產生, 逐項證據來自 [Resume.md](../../Resume.md), `未逐條人工校對的部分以原文為準`.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 資安專業 (偵測, 事件應變, 滲透, IAM) | 領域 | 補資安基礎與一個偵測專案 | 6-12 個月 |
| LLM 應用 (RAG, 評測, 微調) | 技能 | 做一個含 RAG 與評測的專案 | 2-4 個月 |

`缺了會怎樣`: 資料工程 / 資料平台職缺, 履歷偏 OLTP 資料層, 沒有 Spark / Airflow / dbt 這類分析型資料平台實作. 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 做 Spark + Airflow 專案; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 視簽證與意願而定, 非主投.

## 我的對位敘事 (Positioning Angle)

主軸走 `分散式系統與高流量 + 可靠度與事故處理 + 部署工具鏈 (deploy-only)`. 不可主張: RAG, 向量搜尋, Agent 評測或模型訓練經驗; Kubernetes / Terraform 平台擁有權 (只有部署層). 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
