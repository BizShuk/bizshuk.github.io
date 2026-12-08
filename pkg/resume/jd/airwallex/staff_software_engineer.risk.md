---
company: "Airwallex"
title: "Staff Software Engineer, Risk"
department: "Engineering / Risk Platform"
role_type: staff_ic
role_facing: internal
domain: payments
job_post_id: "9ff4c0f1-d279-40c4-8dfd-beba4ba69815"
url: "https://jobs.ashbyhq.com/airwallex/9ff4c0f1-d279-40c4-8dfd-beba4ba69815"
source: ashby
posted: 2026-03-06
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: 10
education: bachelor_cs
score: 68
status: not_applied
status_updated: 2026-12-07
---
# Airwallex - Staff Software Engineer, Risk

[← 回到 Airwallex 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `68 / 100`
>
> `結論`: Risk Platform 的 Staff SWE, 主導即時偵測, 決策引擎與風控工具的技術方向, 主要用 Java 與 Spring Boot. `10+` 年後端, 分散式系統 (事件驅動, 分片, 一致性, 快取, 韌性), 可觀測與營運都對得上, Essentials 的高風險領域允許支付 (`risk, fraud, fintech, payments, banking...`); 缺口是 Java 並發 / NIO 強項, 以及 Preferred 的風控元件 (規則引擎, 特徵庫, 模型服務) 與 ML 生產經驗. Staff 級比履歷職級高一級.
>
> `符合的部分`:
>
> - `10+ years` 後端與營運複雜分散式系統: 12+ 年, 錢包資料層, 99.99% SLO.
> - `risk, fraud, fintech, payments, banking, trading` 高風險領域: 支付與錢包.
> - 事件驅動, 分片, 一致性模型, 快取與韌性模式: 全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO; 分片多以 user id; 跨資料中心備援.
> - Spring / Spring Boot, Gradle / Maven; Docker 與 Kubernetes: Java Spring 約 4.5 年, Docker 與 Kubernetes (部署使用).
> - 可觀測與營運 (日誌, 指標, 追蹤, 事故管理), SLI / SLO, 容量規劃, 優雅降級, 重試, 逾時, backpressure: DataDog / Prometheus / Grafana / Jaeger, on-call.
> - 無正式管理權的技術領導與 mentor: RFC, code review 標準.
>
> `不符合的部分`:
>
> - `Strong proficiency in Java ... multithreading, performance tuning, NIO`: Java 約 4.5 年, 近年是 Go, 不可主張仍是 Java 並發專家.
> - Preferred 的規則引擎, 特徵庫, 模型服務, A/B 實驗平台, ML 生產: 沒有.
> - Preferred 的 PCI DSS, SOC 2: 沒有認證或直接經驗.
> - Staff 級別比履歷職級高一級.
>
> `風險與紅旗`:
>
> - Ashby 頁寫明在新加坡辦公室每週五天, 是出勤前提, 不是分數問題.
> - 發佈日 2026-03-06 已掛約 9 個月, 可能長期未填.
>
> `投遞前必問`:
>
> - Java 並發強項是否可用 Go 並發經驗折算.
> - 風控領域不足是否被接受.
> - 薪帶未在 Ashby 頁公開, 投遞前要問範圍.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Airwallex |
| 職稱 (Title) | Staff Software Engineer, Risk |
| 部門 (Department) | Engineering / Risk Platform |
| 角色類型 (Role Type) | `staff_ic` · `internal` · `payments` |
| 分軌 (Track) | `business` (Risk Platform: 即時偵測, 決策引擎) |
| 職級 (Level) | Staff |
| 地點 (Location) | 新加坡, 官方標示 OnSite |
| 職缺編號 (Job Post ID) | Ashby `9ff4c0f1-d279-40c4-8dfd-beba4ba69815` |
| 原始連結 (Original Link) | [Ashby](https://jobs.ashbyhq.com/airwallex/9ff4c0f1-d279-40c4-8dfd-beba4ba69815) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | `10+` 年後端 |
| 學歷要求 (Min Qualification) | Computer Science 或相關學士, 或同等實務經驗 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 發佈日期 (Posted) | 2026-03-06 |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

Risk Platform 建構位於 Airwallex 與每一筆資金流之間的決策基礎設施, 以毫秒級判斷新註冊是否真實, 付款是否安全, 登入者是否本人.

## 崗位職責 (Responsibilities)

- 主導即時偵測, 決策引擎與風控工具的技術方向.
- 設計並演進事件驅動風控系統: 微服務, 串流管線, 特徵庫與模型服務層.
- 端到端擁有複雜專案, 主導設計審查, RFC 與架構討論.
- 提升營運卓越: on-call, 事故回應, SLI / SLO, 容量規劃與韌性模式.
- 指導並提升工程師, 含資深 IC.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文 `Essentials`:

- 10+ years of back-end engineering experience, including substantial experience owning and operating complex distributed systems in production.
- Deep experience in risk, fraud, fintech, payments, banking, trading, or another high-stakes domain where correctness and reliability are critical.
- Strong proficiency in Java, including multithreading, high-concurrency patterns, performance tuning, and networked service design across I/O/NIO, HTTP/TCP, and REST.
- Hands-on experience designing distributed systems, including event-driven architectures, partitioning and sharding, consistency models, caching strategies, and resilience patterns.
- Proficiency with Spring or Spring Boot and build tools such as Gradle or Maven.
- Practical production experience with Docker and Kubernetes.
- Solid understanding of observability and operations, including logging, metrics, tracing, dashboards, and incident management for large-scale systems.
- Experience leading complex technical initiatives end to end and influencing engineers and stakeholders without relying on formal management authority.
- Strong communication skills, with the ability to explain complex technical topics clearly to engineers, product managers, and non-technical stakeholders.
- A bachelor’s degree in Computer Science or a related field, or equivalent practical experience.

`加分要求 (Preferred)` — 原文 `Preferred`:

- Experience with risk-specific components such as rule engines, feature stores, model-serving frameworks, real-time stream processing, and A/B testing or experimentation platforms.
- Working knowledge of machine learning in production, including model lifecycle, feature engineering, evaluation metrics, and online/offline consistency.
- Experience with modern data and storage technologies such as Cassandra, Redis, NoSQL databases, Hadoop, Kafka, Flink, or Spark.
- Polyglot engineering experience with Kotlin, Scala, Python, or Golang.
- Cloud experience with Alibaba Cloud, AWS, or GCP, including cloud networking, security best practices, and cost awareness.
- Familiarity with regulatory and security standards relevant to payments and financial services, such as PCI DSS, SOC 2, and data privacy and protection best practices.
- Demonstrated impact as a Staff or Principal Engineer, or equivalent, in a high-growth, high-scale environment.

`其他條件 (Other)`:

- 新加坡辦公室一週五天. 薪酬官方頁未公開.
- 2026-12-07 以 Ashby 公開 posting API 取回全文, 該職缺仍列在 Singapore / Engineering / Full time 篩選內. `source` 寫 `ashby`.

## 我的對位敘事 (Positioning Angle)

主軸走 `10+ 年後端 + 錢包資料層高可用 + 一致性與韌性 + 事故處理`. Java 並發與風控領域誠實講, 近年 Go 為主.
