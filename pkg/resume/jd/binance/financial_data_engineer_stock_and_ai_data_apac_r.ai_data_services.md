---
company: "Binance"
title: "Financial Data Engineer, Stock & AI Data（APAC - Remote)"
department: "AI-Data Services"
role_type: ic
role_facing: internal
domain: crypto
job_post_id: "5014488101"
url: "https://job-boards.eu.greenhouse.io/binance/jobs/5014488101"
source: greenhouse
posted: 2026-10-23
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: 5
education: bachelor_cs
score: 42
status: not_applied
status_updated: 2026-12-10
---
# Binance - Financial Data Engineer, Stock & AI Data（APAC - Remote)

[← 回到 Binance 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `42 / 100`
>
> `結論`: AI / ML 工程職缺, 履歷只有 GPU 推論排程與個人 Agent 專案, 缺模型訓練與 RAG 生產經驗. 結構性缺口大, 見缺口分析, 不建議投.
>
> `符合的部分`:
>
> - `支付與金融交易`: ByteDance 錢包資料層: 對帳, 交易一致性, 跨資料中心交易資料備援, 約 5 億用戶, `20k` DB TPS.
> - `分散式系統與高流量`: ByteDance 錢包資料層: 全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO, 2x 負載測試.
> - `災備與資料遷移`: 跨資料中心災備框架 (binlog, RPO ≤1 分鐘, RTO 5 分鐘), 約 25 天線上零停機用戶級資料遷移.
> - `Java / Spring`: Java (Spring Boot, Batch, Data, MVC) 約 4.5 年, Change Healthcare 主力.
> - `微服務與 API`: Go 微服務 (Kitex / gRPC), 微服務拆分與治理, Java Spring 服務.
>
> `不符合的部分`:
>
> - `系統底層 / C++ / 嵌入式 / 多媒體`: 履歷沒有 C++ 或 Rust 生產經驗, 沒有嵌入式, 核心或多媒體堆疊經驗.
> - `資料工程平台 (Spark, Airflow, dbt, 資料倉儲)`: 履歷資料工作偏 OLTP 資料層與離線回補協作, 沒有 Spark / Airflow / dbt 資料平台實作.
> - `Python 作為主力`: 履歷 Python 只到腳本與簡單功能測試, 不可主張 Python 生產開發.
>
> `風險與紅旗`:
>
> - 澳洲工作權: 使用者是新加坡 PR, 不具澳洲工作權, 在澳洲工作需要雇主擔保簽證 (見 [job-sources/australia.md](../../job-sources/australia.md)).
> - 出勤安排 (原文): `• Flexible working hours, remote-first, and casual work attire`
>
> `投遞前必問`:
>
> - 簽證擔保意願與時程 (使用者是新加坡 PR, 無澳洲工作權).
> - 薪帶原文未公開, 投遞前要問範圍 (不主動提供期望或現職薪資).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Binance |
| 職稱 (Title) | Financial Data Engineer, Stock & AI Data（APAC - Remote) |
| 部門 (Department) | AI-Data Services |
| 角色類型 (Role Type) | `ic` · `internal` · `crypto` |
| 分軌 (Track) | `ai` |
| 職級 (Level) | Mid |
| 地點 (Location) | Australia; Hong Kong; Singapore; Taiwan |
| 職缺編號 (Job Post ID) | `5014488101` |
| 原始連結 (Original Link) | [Greenhouse](https://job-boards.eu.greenhouse.io/binance/jobs/5014488101) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 5+ 年 (原文) |
| 學歷要求 (Min Qualification) | 原文提及學位 (見任職要求) |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 2026-10-23 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

Binance is a leading global blockchain ecosystem behind the world’s largest cryptocurrency exchange by trading volume and registered users. We are trusted by 300+ million people in 100+ countries for our industry-leading security, user fund transparency, trading engine speed, deep liquidity, and an unmatched portfolio of digital-asset products. Binance offerings range from trading and finance to education, research, payments, institutional services, and more. Our mission is to increase the freedom of money and financial access for people around the world.

## 崗位職責 (Responsibilities)

- You will participate in building the core data foundation for Binance's stock and related financial market businesses, responsible for the full pipeline from data source discovery, evaluation, ingestion, and integration to unified modeling, real-time processing, quality governance, and data services. Beyond completing defined integrations, we expect you to leverage industry expertise to continuously identify better data sources and technical solutions, enabling new markets, products, and data to serve trading products and AI quickly and reliably.
- Conduct research, technical evaluation, ingestion, integration, cleansing, standardization, computation, storage, and servicing of financial market data, covering securities master data, real-time and historical market data, fundamentals, corporate actions, indices, and business-required product and risk data; responsible for source ingestion, raw retention, and stable delivery to knowledge engineering pipelines for content-type data such as announcements, news, and research reports.
- Design scalable unified data models and integration frameworks, handling different markets' trading calendars, time zones, currencies, security identifiers, listing relationships, lifecycles, and data corrections, supporting rapid onboarding of new markets and sources.
- Build batch-stream unified data pipelines centered on Flink, continuously optimizing latency, throughput, query performance, stability, and cost, while supporting consumer trading products, research analysis, and AI scenarios.
- Establish data quality and service level frameworks, taking responsibility for completeness, accuracy, timeliness, consistency, and traceability; build automated reconciliation, anomaly detection, monitoring and alerting, raw data replay, backfill, and fault recovery capabilities.
- Evaluate different sources (vendors, exchanges, APIs, file feeds, compliance collection) for coverage, quality, stability, revision mechanisms, and technical fit; collaborate with product, procurement, legal, and compliance teams to clarify usage, display, derivative, retention, and redistribution boundaries; drive rational primary/backup source strategies and alternatives.
- Define data semantics, metric definitions, and service contracts jointly with trading product, data platform, AI engineering, and algorithm teams, ensuring consistent and reliable usage of the same stock facts across different products.
- Drive data engineering efficiency and technical quality improvements, including metadata, data lineage, automated testing, CI/CD, task orchestration, capacity governance, and AI-assisted development.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求區:

- Master's degree or above in Computer Science, Software Engineering, Mathematics, Statistics, or related field; 5+ years of experience in data development, big data, or data platforms.
- Familiar with stock markets and the investor research and decision-making workflow; understand trading mechanisms, market data, fundamentals and financial reports, corporate actions, valuation, and major market events; able to explain the complete pipeline of at least one type of financial data from source to user-facing product and key quality risks.
- Proficient in SQL and Flink, with experience in large-scale real-time data processing, performance tuning, stability governance, and production issue troubleshooting.
- Proficient in at least one of Java, Scala, or Python; familiar with Kafka, Spark, and ClickHouse, Doris, HBase, Elasticsearch, or other distributed storage and analytics technologies.
- Familiar with data modeling, task scheduling, metadata, data lineage, data governance, and service levels; able to independently resolve cross-system data consistency issues.
- High standards for data quality; able to design reproducible reconciliation, anomaly detection, backfill, and degradation strategies — not just completing data development tasks.
- Experience with data source selection or production ingestion; able to articulate trade-offs between build vs. buy, multi-source verification, vendor dependency, and alternative solutions.
- Strong business understanding and cross-team collaboration skills; able to translate trading, risk, research, or AI problems into clear data models and data contracts.

`加分要求 (Preferred)` — 原文加分區:

- Experience with stock data at brokerages, market data services, financial data, wealth management, or fintech platforms.
- Familiarity with US stock market structure, trading calendars, pre/post-market sessions, corporate actions, and adjustment rules; experience with other stock markets also a plus.
- Data experience with stock-related derivatives, ETFs, indices, or tokenized products.
- Experience building low-latency market data pipelines, securities master data platforms, multi-market data models, quantitative research platforms, or large-scale backtesting data systems.
- Experience with data anomaly detection, knowledge graphs, financial entity alignment, or building high-quality financial datasets for LLMs and retrieval-augmented generation (RAG).

`Why Binance`:

- Shape the future of finance
- Collaborate with world-class talent in a user-centric global organization with a flat structure
- Tackle challenging projects in a fast-paced and innovative enviornment with autonomy
- Thrive in a results-driven workplace with opportunities for career growth and continuous learning
- Competitive salary and company benefits
- Remote-first, work-from-home arrangement (may vary depending on the nature of the role and team)
- Binance is committed to being an equal opportunity employer. We believe that having a diverse workforce is fundamental to our success.
- By submitting a job application, you acknowledge that you have read our Candidate Privacy Notice.
- We may use artificial intelligence (AI) tools to support parts of the hiring process, such as reviewing applications, analyzing resumes, or assessing responses and identifying potential inconsistencies or verification signals in application materials based on available information. These tools assist our recruitment team but do not replace human judgment. Final hiring decisions are ultimately made by humans. If you would like more information about how your data is processed, please contact us.

`其他條件 (Other)`:

- 地點 / 出勤: Australia; Hong Kong; Singapore; Taiwan. 原文: `• Flexible working hours, remote-first, and casual work attire`
- 2026-12-10 由 Greenhouse 公開職缺 API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由履歷對照原文的規則式評分產生, 逐項證據來自 [Resume.md](../../Resume.md), `未逐條人工校對的部分以原文為準`.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 系統底層 / C++ / 嵌入式 / 多媒體 | 技能 | 做低層 C++ / Rust 專案 | 6-12 個月 |
| 資料工程平台 (Spark, Airflow, dbt, 資料倉儲) | 領域 | 做 Spark + Airflow 資料管線專案 | 3-6 個月 |
| Python 作為主力 | 技能 | 寫一個 Python 生產服務專案 | 3-6 個月 |

`缺了會怎樣`: AI / ML 工程職缺, 履歷只有 GPU 推論排程與個人 Agent 專案, 缺模型訓練與 RAG 生產經驗. 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 做 RAG + 評測專案; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 不值得轉向, 分數低且軌道不同.

## 我的對位敘事 (Positioning Angle)

主軸走 `支付與金融交易 + 分散式系統與高流量 + 災備與資料遷移`. 不可主張: Python 生產開發 (只說用在腳本與簡單功能測試); C++ / Rust 生產經驗. 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
