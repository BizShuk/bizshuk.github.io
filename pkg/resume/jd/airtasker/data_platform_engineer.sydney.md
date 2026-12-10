---
company: "Airtasker"
title: "Data Platform Engineer"
department: "Engineering"
role_type: ic
role_facing: internal
domain: data_ai
job_post_id: "8dbc31ee-7885-4f89-afd7-f8b871dfa8e1"
url: "https://jobs.ashbyhq.com/airtasker/8dbc31ee-7885-4f89-afd7-f8b871dfa8e1"
source: ashby
posted: 2026-12-09
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: null
education: null
score: 56
status: not_applied
status_updated: 2026-12-10
---
# Airtasker - Data Platform Engineer

[← 回到 Airtasker 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `56 / 100`
>
> `結論`: 資料平台工程 (dbt 類轉換, Dagster 編排, AWS + Terraform), 履歷偏 OLTP 資料層與後端, 沒有分析型資料平台工具實作, Python 在這裡是主力工具. 職級偏 Mid, 低於履歷資歷 (12+ 年), 屬往下走的位子, 薪酬錨點也會偏低. 有結構性缺口, 見缺口分析, 投遞前要評估值不值得.
>
> `符合的部分`:
>
> - `分散式系統與高流量`: ByteDance 錢包資料層: 全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO, 2x 負載測試.
> - `可靠度與事故處理`: 約 3.5 年 on-call, 99.99% SLO, Redis 單分片事故與連鎖故障, DB 鎖競爭事故追查.
> - `微服務與 API`: Go 微服務 (Kitex / gRPC), 微服務拆分與治理, Java Spring 服務.
> - `AWS`: AWS Solutions Architect Associate (2018), Change Healthcare 的 AWS 專案 (S3, Lambda, SQS, SNS, RDS) 與自寫 Lambda 框架.
> - `資料庫與快取`: MySQL / PostgreSQL / Redis / MongoDB / DynamoDB 實戰, 分片 (多以 user id), SQL 調校與索引設計.
>
> `不符合的部分`:
>
> - `機器學習 / 模型訓練`: 履歷只有 GPU 推論排程 (TSMC), 沒有模型訓練或 ML 產品經驗.
> - `Python 作為主力`: 履歷 Python 只到腳本與簡單功能測試, 不可主張 Python 生產開發.
>
> `風險與紅旗`:
>
> - 澳洲工作權: 使用者是新加坡 PR, 不具澳洲工作權, 在澳洲工作需要雇主擔保簽證 (見 [job-sources/australia.md](../../job-sources/australia.md)).
> - 出勤安排 (原文): `This is a Sydney based role with 2 days per week in the office.`
> - 職級低於履歷資歷, 面談可能被認為 overqualified.
>
> `投遞前必問`:
>
> - 簽證擔保意願與時程 (使用者是新加坡 PR, 無澳洲工作權).
> - 薪帶原文未公開, 投遞前要問範圍 (不主動提供期望或現職薪資).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Airtasker |
| 職稱 (Title) | Data Platform Engineer |
| 部門 (Department) | Engineering |
| 角色類型 (Role Type) | `ic` · `internal` · `data_ai` |
| 分軌 (Track) | `data` |
| 職級 (Level) | Mid |
| 地點 (Location) | Sydney, Australia |
| 職缺編號 (Job Post ID) | `8dbc31ee-7885-4f89-afd7-f8b871dfa8e1` |
| 原始連結 (Original Link) | [Ashby](https://jobs.ashbyhq.com/airtasker/8dbc31ee-7885-4f89-afd7-f8b871dfa8e1) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未寫明年資 |
| 學歷要求 (Min Qualification) | 未另寫學位門檻 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 2026-12-09 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

Hey there! Thanks for stopping by. We’re Airtasker, the tech company that connects people who need to get things done with those who have the skills to do it. Our mission is to empower people to realise the full value of their skills. This doesn’t just apply to those who use our product. It’s also for our whole team of go-getters who bring the product to life and deliver impact to our community on a daily basis. Because we believe work (and life) is always better when you truly know and appreciate your strengths and skills. We're looking for a Data Platform Engineer to help build and operate the data infrastructure powering reporting, analyti...

## 崗位職責 (Responsibilities)

`原頁沒有明確分節, 以下為原文全文 (已移除公司福利與平等機會等範本段落)`:

- Hey there! Thanks for stopping by. We’re Airtasker, the tech company that connects people who need to get things done with those who have the skills to do it.
- Our mission is to empower people to realise the full value of their skills. This doesn’t just apply to those who use our product. It’s also for our whole team of go-getters who bring the product to life and deliver impact to our community on a daily basis. Because we believe work (and life) is always better when you truly know and appreciate your strengths and skills.
- We're looking for a Data Platform Engineer to help build and operate the data infrastructure powering reporting, analytics, and AI products across Airtasker.
- This is a hands-on engineering role where your work has a direct line to business outcomes. You'll own meaningful pieces of the platform - clean dbt models other teams rely on, reliable Dagster pipelines that recover gracefully, and ingestion connectors that just work. You'll grow your scope across cloud infrastructure, orchestration, governance, and the AI-enabled pipelines reshaping what data teams can deliver.
- This is a Sydney based role with 2 days per week in the office.

`What you'll do`:

- Build and maintain core data pipelines: Design and operate reliable, business-ready data models and transformation pipelines using dbt, SQL, and Python to support analytics and downstream use cases.
- Scale our data platform: Contribute to the design and operation of AWS-based data infrastructure (including Terraform), balancing scalability, reliability, and cost effectiveness.
- Strengthen orchestration and reliability: Help build and evolve our Dagster-based orchestration platform, improving monitoring, resilience, and operational maturity.
- Enable self-service analytics: Deliver high-quality foundational datasets and tooling that improve data accessibility and accelerate decision-making across the business.
- Improve data quality and trust: Apply software engineering best practices (CI/CD, testing, documentation) to ensure data products are robust, auditable, and trusted.
- Collaborate and automate: Work closely with analysts, data scientists, and engineers, and use Python to automate workflows and continuously improve the data platform, including supporting production ML use cases.
- We'd love to hear from you if you tick some of these boxes:
- A solid understanding of the data lifecycle, from ingestion through to analysis and consumption.
- Strong SQL skills for data modelling, transformation, and analysis.
- Hands-on experience using dbt in a professional or personal project setting.
- Familiarity with software engineering principles, including version control, testing, and CI/CD.
- Experience using Python for scripting, automation, or data manipulation.
- The ability to understand business problems and translate them into clear data models and pipelines.
- Strong problem-solving skills and comfort working through ambiguity and evolving requirements.
- A collaborative mindset, curiosity to learn, and a desire to deliver meaningful business outcomes through data.

`Bonus points`:

- Experience working with a modern cloud data warehouse such as Snowflake.
- Exposure to AWS data services such as S3, Glue, or Lambda.
- Exposure to Data Orchestration platforms like Airflow or Dagster.
- Familiarity with MLOps concepts or tools such as SageMaker.
- Experience working with business stakeholders or supporting business-facing analytics and reporting.

`Why you’ll love working here`:

- We empower everyone at Airtasker to realise the full value of their skills, and we’re lucky that the mission behind our marketplace is one we get to live inside the business too. We see everyone as an individual, and we’re proud of the collaborative, diverse and high performing culture we’ve built together.
- Here’s a taste of what’s on offer.

`Thriving`:

- Hybrid working: we come together in our Sydney office on Tuesdays and Thursdays, and you choose where you work the rest of the week.
- Airtime: meeting-light Fridays for deep, focused work, while staying online and responsive as usual.
- Recharge days: a company-wide Recharge Day each quarter, equivalent to 4 extra days of leave a year.
- Wellbeing support: confidential access to GPs, dietitians, counsellors and mental health specialists through our Employee Assistance Program.
- Tasty Tuesdays: a free, catered lunch every Tuesday you’re in the office.

`Rewarding`:

- Airtasker credits: $1000 worth every year to help you tick off your to-do list and connect with our community of Taskers.
- Tenure leave: from your 3rd anniversary, 3 extra days of leave a year, rising to a maximum of 5.
- Birthday leave: an extra day of leave in your birthday week.
- Celebration swap: swap national, state or territory public holidays for the ones that matter to you.

`Growing and belonging`:

- Airpowerment Fund and learning allowance: $200 for health and wellbeing plus $300 for learning and development. You can also put your Airpowerment Fund towards learning, taking it to $500 a year.
- Global company: we operate across more than one country, so your work and ideas can reach well beyond a single market.
- Belonging and celebrating: join DAREtasker, our Diversity, Equity and Inclusion committee, or the Vibe Committee, and help us celebrate each other through our peer-nominated Values Awards.
- At Airtasker we believe in culture add: each person brings their own background and experiences to our cultural tapestry. We’re committed to equal employment opportunity and encourage applications from people of all backgrounds.

`#LI-TR1 #LI-Hybrid`:


## 任職要求 (Requirements)

`硬性要求 (Must-have)` 與 `加分要求 (Preferred)`: 見上方崗位職責區的原文全文, 原頁沒有拆分.

`其他條件 (Other)`:

- 地點 / 出勤: Sydney, Australia. 原文: `This is a Sydney based role with 2 days per week in the office.`
- 2026-12-10 由 Ashby 公開 posting API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由規則式評分起算, 再依人工讀原文調整.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 機器學習 / 模型訓練 | 技能 | 補 ML 工程專案與模型服務 | 6-12 個月 |
| Python 作為主力 | 技能 | 寫一個 Python 生產服務專案 | 3-6 個月 |

`缺了會怎樣`: 資料工程 / 資料平台職缺, 履歷偏 OLTP 資料層, 沒有 Spark / Airflow / dbt 這類分析型資料平台實作. 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 做 Spark + Airflow 專案; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 視簽證與意願而定, 非主投.

## 我的對位敘事 (Positioning Angle)

主軸走 `分散式系統與高流量 + 可靠度與事故處理 + 微服務與 API`. 不可主張: Python 生產開發 (只說用在腳本與簡單功能測試); RAG, 向量搜尋, Agent 評測或模型訓練經驗; Kubernetes / Terraform 平台擁有權 (只有部署層). 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
