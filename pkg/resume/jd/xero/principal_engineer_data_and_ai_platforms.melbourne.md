---
company: "Xero"
title: "Principal Engineer - Data & AI Platforms"
department: "Engineering"
role_type: staff_ic
role_facing: internal
domain: data_ai
job_post_id: "0e96cb10-cb0e-4f98-9049-e52f2ea2c7d7"
url: "https://jobs.ashbyhq.com/xero/0e96cb10-cb0e-4f98-9049-e52f2ea2c7d7"
source: ashby
posted: 2026-12-07
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: null
education: null
score: 44
status: not_applied
status_updated: 2026-12-10
---
# Xero - Principal Engineer - Data & AI Platforms

[← 回到 Xero 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `44 / 100`
>
> `結論`: AI / ML 工程職缺, 履歷只有 GPU 推論排程與個人 Agent 專案, 缺模型訓練與 RAG 生產經驗. 結構性缺口大, 見缺口分析, 不建議投.
>
> `符合的部分`:
>
> - `Go`: Go 是近年主力語言 (ByteDance Kitex / gRPC 微服務).
> - `可靠度與事故處理`: 約 3.5 年 on-call, 99.99% SLO, Redis 單分片事故與連鎖故障, DB 鎖競爭事故追查.
> - `Java / Spring`: Java (Spring Boot, Batch, Data, MVC) 約 4.5 年, Change Healthcare 主力.
> - `技術領導與標準`: 帶 3-6 人技術領導, code review 標準, RFC, 面試約 100 人.
> - `部署工具鏈 (deploy-only)`: Docker, Kubernetes (Istio), Terraform, Argo CD GitOps 用於部署與 CI/CD, 不是平台擁有者.
>
> `不符合的部分`:
>
> - `資料工程平台 (Spark, Airflow, dbt, 資料倉儲)`: 履歷資料工作偏 OLTP 資料層與離線回補協作, 沒有 Spark / Airflow / dbt 資料平台實作.
> - `Python 作為主力`: 履歷 Python 只到腳本與簡單功能測試, 不可主張 Python 生產開發.
>
> `風險與紅旗`:
>
> - 澳洲工作權: 使用者是新加坡 PR, 不具澳洲工作權, 在澳洲工作需要雇主擔保簽證 (見 [job-sources/australia.md](../../job-sources/australia.md)).
> - 出勤安排 (原文): `This role can be based in our Sydney or Melbourne office, with flexible hybrid working. The team aims to come together in the office once a week on Thursdays and connect over lunch...`
>
> `投遞前必問`:
>
> - 簽證擔保意願與時程 (使用者是新加坡 PR, 無澳洲工作權).
> - 薪帶原文未公開, 投遞前要問範圍 (不主動提供期望或現職薪資).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Xero |
| 職稱 (Title) | Principal Engineer - Data & AI Platforms |
| 部門 (Department) | Engineering |
| 角色類型 (Role Type) | `staff_ic` · `internal` · `data_ai` |
| 分軌 (Track) | `ai` |
| 職級 (Level) | Principal |
| 地點 (Location) | Melbourne / Sydney, Australia |
| 職缺編號 (Job Post ID) | `0e96cb10-cb0e-4f98-9049-e52f2ea2c7d7` |
| 原始連結 (Original Link) | [Ashby](https://jobs.ashbyhq.com/xero/0e96cb10-cb0e-4f98-9049-e52f2ea2c7d7) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未寫明年資 |
| 學歷要求 (Min Qualification) | 未另寫學位門檻 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 2026-12-07 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

原文未另分節描述團隊.

## 崗位職責 (Responsibilities)

- Every company is working out how to make its data usable by AI agents. Here, you'll get to do it hands-on, at scale, on the platform that sits underneath AI and analytics for the whole of Xero. As Principal Engineer for our Data & AI Platform, you'll set the technical direction over a two to three year horizon and shape it by building: writing production code, prototyping new capabilities and setting the bar through design and code review. There's very little legacy to unwind and a business keen to move fast, so you'll be shaping something close to a clean slate.
- You'll design the context layer, MCP access to governed data, rich metadata and a consistent metrics layer that let AI agents and people find, understand and trust our data. You'll also guide our move to an open source core built on standards like Apache Iceberg, keeping the platform reliable, secure and cost-efficient as it grows. It's work that's visible across the company, reaches the wider industry through open source, and helps us Go Further for the millions of small businesses who rely on Xero.

`The team & how they connect`:

- You'll join the Data & AI Platform team within Xero's Data and Science Team, reporting to the GM, Data & AI Platform. The team looks after the platform that powers analytics, data products and governed AI and agent workloads across Xero, partnering closely with AI teams, functional data teams and engineering teams across geographies. It's a highly collaborative group that loves learning together, sharing knowledge through AMAs, fireside chats, retros and shareback sessions.

`The team is currently working on`:

- Moving to an open source core, starting with Apache Iceberg, choosing what to build, adopt or contribute upstream, alongside cloud-native infrastructure and production code in languages like Python, Java, Go and Scala.
- Building our internal agentic platform, visible right up to our executive team, with a context layer, MCP access, rich metadata and a metrics layer that give agents governed data with user permissions carried through.
- Designing automated golden paths for ingestion, modelling, access and publishing, with governance, quality and cost controls built in as code.
- Expanding into experimentation and a company-wide metrics platform, all self-service, so teams can Go Fast with data they trust.

`Where and how you can work`:

- This role can be based in our Sydney or Melbourne office, with flexible hybrid working. The team aims to come together in the office once a week on Thursdays and connect over lunch. You'll also join an on-call roster to help keep Xero's products running around the clock, with expectations agreed with your people leader in line with our On-Call Policy.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求區:

- You bring strong, current software engineering skills, writing production code in a language like Python, Java, Go or Scala with sound design, testing and CI/CD habits.
- Running data platforms in production at scale is familiar ground, from lakehouses and batch and streaming ingestion to orchestration, transformation and data quality tooling.
- A deep grasp of platform internals, reliability practice and governance in code, from storage formats and schema evolution to SLOs and access control, helps you make the platform faster, safer and more cost-efficient.
- You'll Go Bold with open source, bringing hands-on experience running technologies like Apache Iceberg, Spark or Trino at scale and, ideally, a history of contributing upstream.
- Familiarity with the building blocks of AI and agent workloads, such as evaluation, observability, durable execution and governed context, means you know what makes data agent-ready.
- People around you grow as you Go Together, mentoring engineers, building alignment across teams and sharing a clear technical direction with audiences at every level.
- Apply even if your experience isn't a perfect match! At Xero, we hire based on your skills, passion, and the unique perspective you can bring to enhance our culture and team.

`其他條件 (Other)`:

- 地點 / 出勤: Melbourne / Sydney, Australia. 原文: `This role can be based in our Sydney or Melbourne office, with flexible hybrid working. The team aims to come together in the office once a week on Thursdays and connect over lunch...`
- 2026-12-10 由 Ashby 公開 posting API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由履歷對照原文的規則式評分產生, 逐項證據來自 [Resume.md](../../Resume.md), `未逐條人工校對的部分以原文為準`.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 資料工程平台 (Spark, Airflow, dbt, 資料倉儲) | 領域 | 做 Spark + Airflow 資料管線專案 | 3-6 個月 |
| Python 作為主力 | 技能 | 寫一個 Python 生產服務專案 | 3-6 個月 |

`缺了會怎樣`: AI / ML 工程職缺, 履歷只有 GPU 推論排程與個人 Agent 專案, 缺模型訓練與 RAG 生產經驗. 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 做 RAG + 評測專案; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 不值得轉向, 分數低且軌道不同.

## 我的對位敘事 (Positioning Angle)

主軸走 `Go + 可靠度與事故處理 + Java / Spring`. 不可主張: Python 生產開發 (只說用在腳本與簡單功能測試). 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
