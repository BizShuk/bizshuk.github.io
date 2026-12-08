---
company: "OKX"
title: "Senior/Staff Software Engineer, Liquidity Platform"
department: "Engineering"
role_type: ic
role_facing: internal
domain: low_latency_trading
job_post_id: "7774178003"
url: "https://job-boards.greenhouse.io/okx/jobs/7774178003"
source: greenhouse
posted: 2026-06-16
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: 3
education: bachelor_stem
score: 35
status: not_applied
status_updated: 2026-12-07
---
# OKX - Senior/Staff Software Engineer, Liquidity Platform

[← 回到 OKX 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `35 / 100`
>
> `結論`: 流動性平台, 需要 FIX 5.0+, 市場微結構, 訂單生命週期, PnL / 保證金, 以及低延遲系統. 履歷沒有交易背景.
>
> `符合的部分`:
>
> - 年資: JD 提到 `8` 年級距, 履歷 12+ 年軟體工程, 碩士 CS.
> - Java: Change Healthcare 約 4.5 年 (Spring Boot / MVC / Batch / Data).
> - 大規模高可用: ByteDance 錢包資料層全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO.
> - 錢包與交易一致性: ByteDance 錢包資料層的對帳, 交易一致性與跨資料中心交易資料備援; 另有清算結算服務重試造成鎖競爭事故的排查.
> - 資料庫與快取: MySQL / PostgreSQL, Redis, MongoDB / DynamoDB, 以 user id (少數 order id) 分片.
> - 訊息系統: Kafka, RocketMQ / RabbitMQ, AWS SQS / SNS.
>
> `不符合的部分`:
>
> - FIX 協定與 TCP/UDP 優化: 沒有.
> - 市場微結構, PnL, margin: 沒有.
> - 低延遲分散式系統: 沒有.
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
| 職稱 (Title) | Senior/Staff Software Engineer, Liquidity Platform |
| 部門 (Department) | Engineering |
| 角色類型 (Role Type) | `ic` · `internal` · `low_latency_trading` |
| 分軌 (Track) | `infra` (平台, 基礎設施, 可靠性或資料平台工程) |
| 職級 (Level) | Senior / Staff |
| 地點 (Location) | 新加坡 (官方地點: Hong Kong, Hong Kong SAR; Singapore, Singapore) |
| 職缺編號 (Job Post ID) | `7774178003` |
| 原始連結 (Original Link) | [官方頁](https://job-boards.greenhouse.io/okx/jobs/7774178003) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 3 年 |
| 學歷要求 (Min Qualification) | STEM 學士 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 發佈日期 (Posted) | 2026-06-16 |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

原文摘要: At OKX, we believe that the future will be reshaped by crypto, and ultimately contribute to every individual's freedom. OKX is a leading crypto exchange, and the developer of OKX Wallet, giving millions access to crypto trading and decentralized crypto applications (dApps). OKX is also a trusted brand by hundreds of large institutions seeking access to crypto markets. We are safe and reliable, bac

## 崗位職責 (Responsibilities)

原文:

- We are hiring software engineers across the Liquidity Platform’s engineering teams. You will design, build, and operate the systems that price, execute, monitor, and safeguard our liquidity-providing business 24/7. You will work closely with liquidity managers, product managers, and desk developers — developing strategies, services, and infrastructure using in-house toolkits — while growing capabilities in inventory and risk management, strategic problem solving, cross-functional collaboration, and effective communication.
- These roles are open to Senior and Staff-level candidates; scope and title are calibrated based on experience and impact. Specializations span Delta One Systematic Trading, Cash OTC, Option Market Making, Trading Infra Service, Data Engineering and Risk & Analytics.
- Design, build, and operate scalable, fault-tolerant, low-latency trading infrastructure and microservices that handle 24/7 crypto market operations.
- Build and maintain connectivity to centralized exchanges, DeFi venues, and counterparties using FIX 5.0+, WebSocket, HTTP/2, and REST — handling the real-world complexities of external integrations and on-chain data.
- Develop and maintain core services across the trading lifecycle: strategy and execution engines, automated pricing and trading bots, order execution and position tracking, trade & position data platforms, and risk & analytics systems.
- Architect and optimize high-throughput order execution with sub-millisecond latency targets, and build real-time market-data pipelines aggregating order books and price feeds across multiple venues.
- Implement pre-trade risk controls, circuit breakers, rate limiters, position/PnL and risk calculations, automated alerting, and high-availability architecture.
- Implement robust monitoring, alerting, and auto-recovery so strategies remain stable, scalable, and self-healing in a 24x7 trading environment.
- Build trusted data models, reconciliation workflows, and data-quality controls with clear lineage, reproducibility, and documentation — delivering outputs for the trading desk, Finance, and Operations.
- Profile and eliminate latency hotspots using garbage-free coding and lock-free concurrency; continuously improve system performance and user experience.
- Collaborate with liquidity managers, product managers, desk developers, risk, finance, and operations to design, implement, and roll solutions into production.
- Conduct code reviews, mentor junior engineers, and uphold scalability, resiliency, maintainability, and security best practices across all development activities.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文:

- STEM foundation: Bachelor’s degree or above in Computer Science, Engineering, Mathematics, Physics, or a related technical discipline; a combined finance background is advantageous.
- Experience: Typically 3–8 years in software or data engineering (level-dependent), ideally with exposure to trading, OMS, middle/post-trade, or latency-sensitive systems.
- Languages: Strong proficiency in one or more of Java (17+), Rust, C++, or Python, with a focus on code quality and operational reliability.
- Systems: Strong understanding of high-performance, low-latency distributed systems, multi-threaded/concurrent programming, and — where relevant — JVM internals and GC behavior.
- Connectivity & protocols: Hands-on experience with FIX 5.0+, WebSocket, HTTP/2, and REST APIs, plus network protocol and TCP/UDP optimization.
- Data & messaging: Strong SQL (MySQL, PostgreSQL — schema design and performance tuning); experience with Redis and Kafka.
- Infrastructure: Comfortable in Linux/Unix environments; familiarity with Docker, Kubernetes, CI/CD pipelines, and cloud platforms (AWS, AliCloud, GCP) and on-premise infrastructure.
- Markets: Understanding of market microstructure, order lifecycle, and core trading concepts such as PnL, margin, leverage, and market risk.
- Mindset: Strong analytical thinking, ownership, and attention to detail; able to work effectively under pressure in a fast-paced environment; a controls mindset around data quality and reproducibility.
- Communication: Excellent communication and collaboration skills across business and technical teams; fluency in English required, with Chinese/Mandarin a strong plus for global, cross-functional work.
- Passion: Genuine interest in crypto markets, blockchain, and the broader financial industry, and a drive to keep learning new technologies.

`加分要求 (Preferred)` — 原文:

- Prior experience in proprietary trading, market making, quantitative research, or front-office technology at exchanges, banks, or investment institutions.
- Experience with execution algorithms (TWAP, VWAP, iceberg, sniper, smart order routing) and backtesting / strategy-simulation frameworks.
- Low-latency tooling and IPC: Aeron, Chronicle Queue, Disruptor, shared-memory messaging, Agrona Collections, Protocol Buffers, SBE.
- Frameworks and libraries such as Spring, Netty, and Vert.x.
- Modern data platforms (Spark/PySpark, Iceberg, ClickHouse, InfluxDB), workflow orchestration (Airflow, Celery), and ML tooling (MLflow, TensorFlow).
- Strong understanding of DeFi, blockchain, smart contracts, and crypto exchange APIs; exposure to event-contract / prediction markets.
- Agentic programming fluency — hands-on use of AI coding tools (e.g., Claude Code, Codex) on real production work.
- Risk and compliance experience; professional certifications such as CFA or FRM.
- Languages: Java 17+, Rust, Python, C++
- Protocols: FIX 5.0+, WebSocket, HTTP/2, REST
- Stack: Spring, Netty, Aeron, Chronicle Queue, Disruptor, Kafka, Redis, etcd, MySQL, PostgreSQL, InfluxDB, ClickHouse, Iceberg, Spark
- Infrastructure: Linux/Unix, Docker, Kubernetes, CI/CD, AWS / AliCloud / GCP
- The Liquidity Platform comprises several engineering teams. Depending on your strengths and interests, you may join one of the following:
- Delta One – Systematic Trading: Build cross-venue liquidity and market-making strategies with deep market-microstructure and execution-optimization focus.
- Option Market Making: Build and operate automated option market-making strategies and pricing systems — managing volatility, greeks, and inventory risk while quoting continuously across crypto options venues.
- Cash OTC: Develop and own OTC trading strategies and their production environment, partnering closely with liquidity and product managers.
- Trading Infra Service: Build and maintain the core strategy engine and trading-infrastructure microservices on a distributed, enterprise-grade architecture. Deliver high-throughput, sub-millisecond order execution, market-data pipelines, and exchange connectivity.
- Data Engineering: Own the trade & position platform end-to-end — venue connectors, the Python + SQL data model, reconciliation, and data-quality controls.
- Risk & Analytics: Build a greenfield, next-generation risk platform — real-time risk monitoring, PnL/risk calculation, alerting, and circuit-breaking strategies.

`其他條件 (Other)`:

- 2026-12-07 以 Greenhouse 公開 board API 取回全文, 當日仍在列. `source` 寫 `greenhouse`.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 交易領域 | 技能 | 不建議轉向 | 6 月以上 |

`缺了會怎樣`: 硬性條件缺口多, 過履歷篩選的機率低, 投遞效益不高.

`怎麼補`: 不建議轉向.

`值不值得轉向`: 不值得為此轉向, 列入參考即可.

## 我的對位敘事 (Positioning Angle)

這檔是低延遲交易職涯, 不建議投. 履歷是高吞吐而非低延遲, C++ / Rust 沒有生產經驗.
