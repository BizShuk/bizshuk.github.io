---
company: "OKX"
title: "Staff Engineer, Machine Learning & Data Infrastructure"
department: "Engineering"
role_type: staff_ic
role_facing: internal
domain: ml_infra
job_post_id: "8206913003"
url: "https://job-boards.greenhouse.io/okx/jobs/8206913003"
source: greenhouse
posted: 2026-11-17
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: null
education: null
score: 30
status: not_applied
status_updated: 2026-12-07
---
# OKX - Staff Engineer, Machine Learning & Data Infrastructure

[← 回到 OKX 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `30 / 100`
>
> `結論`: ML 與資料基礎設施 Staff: Databricks / Spark, 模型生命週期, 推論優化 (ONNX / TensorRT / Triton). 履歷只有 TSMC 5 個月的 GPU 推論排程.
>
> `符合的部分`:
>
> - Go: ByteDance 2023-2026 的主語言, 搭配 Kitex / gRPC 微服務.
> - Java: Change Healthcare 約 4.5 年 (Spring Boot / MVC / Batch / Data).
> - 大規模高可用: ByteDance 錢包資料層全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO.
> - 錢包與交易一致性: ByteDance 錢包資料層的對帳, 交易一致性與跨資料中心交易資料備援; 另有清算結算服務重試造成鎖競爭事故的排查.
> - 資料庫與快取: MySQL / PostgreSQL, Redis, MongoDB / DynamoDB, 以 user id (少數 order id) 分片.
> - 訊息系統: Kafka, RocketMQ / RabbitMQ, AWS SQS / SNS.
>
> `不符合的部分`:
>
> - Databricks / Spark 的深度: 沒有.
> - 模型生命週期與推論優化: 沒有.
> - SageMaker / PAI: 沒有.
>
> `風險與紅旗`:
>
> - OKX 多數職缺同時掛香港與新加坡, 部分職缺寫明優先有香港工作權者, 要先確認新加坡受聘實體.
> - 加密交易所的監管環境變動快, 職缺可能突然關閉.
>
> `投遞前必問`:
>
> - 新加坡受聘實體與工作權要求, 是否優先香港.
> - 實際職級 (Senior 或 Staff) 與薪帶.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | OKX |
| 職稱 (Title) | Staff Engineer, Machine Learning & Data Infrastructure |
| 部門 (Department) | Engineering |
| 角色類型 (Role Type) | `staff_ic` · `internal` · `ml_infra` |
| 分軌 (Track) | `infra` (平台, 基礎設施, 可靠性或資料平台工程) |
| 職級 (Level) | Staff |
| 地點 (Location) | 新加坡 (官方地點: APAC; Singapore, Singapore) |
| 職缺編號 (Job Post ID) | `8206913003` |
| 原始連結 (Original Link) | [官方頁](https://job-boards.greenhouse.io/okx/jobs/8206913003) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未明示 |
| 學歷要求 (Min Qualification) | 未明示 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 發佈日期 (Posted) | 2026-11-17 |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

原文摘要: We are looking for an experienced engineer to lead the architecture and hands-on development of the ML and data infrastructure behind our risk and fraud prevention systems. You will help teams move models from experimentation into reliable production services, improve model execution performance, and build scalable data foundations for training, evaluation, and real-time decisions.

## 崗位職責 (Responsibilities)

原文:

- Improve model inference latency, throughput, resource utilization, and cost. Profile the full prediction path—from feature retrieval and preprocessing to model execution—and deliver measurable improvements without unacceptable model-quality regressions.
- Build reusable infrastructure for model packaging, versioning, deployment, serving, monitoring, and rollback across cloud platforms and regions.
- Design and optimize offline data pipelines on Databricks, Apache Spark, and warehouse/lakehouse technologies, addressing data modeling, partitioning, joins, shuffles, skew, incremental processing, and cost.
- Connect offline and online feature pipelines, ensuring point-in-time correctness, consistent feature definitions, freshness, lineage, and reproducible backfills.
- Evolve reliable feature services and data integrations supporting risk models and decision systems.
- Set technical direction, mentor engineers, and lead delivery across ML, data engineering, cloud infrastructure, security, and product teams.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文:

- A record of building and operating large-scale distributed systems, ML infrastructure, or data platforms, with technical ownership across teams.
- Hands-on experience optimizing production model performance, supported by measurable improvements in latency, throughput, utilization, or cost.
- Deep understanding of Databricks and Spark, or comparable offline data platforms, including execution plans, distributed query optimization, storage layouts, data correctness, and workload cost management.
- Experience with the model lifecycle, including training/serving integration, validation, deployment, observability, and rollback.
- Strong Python, SQL, and at least one backend or systems language such as Java, Scala, Go, or C++.
- Ability to turn ambiguous requirements into clear architecture and deliver maintainable systems through hands-on engineering and technical leadership.
- SageMaker, Alibaba Cloud PAI/EAS, or comparable ML platforms.
- Inference optimization using tools such as ONNX Runtime, TensorRT, or Triton.
- Delta Lake, MLflow, feature stores, Kafka, Flink, and low-latency data stores.
- Fraud detection or financial risk systems.
- All official OKX vacancies are published on this website. While roles may appear on selected third-party platforms from time to time, information on other sites may be inaccurate or outdated. If in doubt, please apply directly through our official careers website.
- Information collected and processed as part of the recruitment process of any job application you choose to submit is subject to OKX's Candidate Privacy Notice.

`加分要求 (Preferred)` — 原文:

- (官方頁未列)

`其他條件 (Other)`:

- 2026-12-07 以 Greenhouse 公開 board API 取回全文, 當日仍在列. `source` 寫 `greenhouse`.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| ML 平台職涯 | 規模 / 職級 | 不建議轉向 | 不可短補 |

`缺了會怎樣`: 硬性條件缺口多, 過履歷篩選的機率低, 投遞效益不高.

`怎麼補`: 不建議轉向.

`值不值得轉向`: 不值得為此轉向, 列入參考即可.

## 我的對位敘事 (Positioning Angle)

這檔偏資料或 ML 職涯, 不是主投. 若要投, 用資料層與分片經驗對位, 並承認資料工程工具鏈是缺口.
