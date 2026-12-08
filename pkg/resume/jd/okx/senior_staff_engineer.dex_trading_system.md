---
company: "OKX"
title: "Senior / Staff Engineer, DEX Trading System"
department: "Engineering"
role_type: ic
role_facing: internal
domain: crypto
job_post_id: "8034335003"
url: "https://job-boards.greenhouse.io/okx/jobs/8034335003"
source: greenhouse
posted: 2026-10-16
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: 5
education: null
score: 68
status: not_applied
status_updated: 2026-12-07
---
# OKX - Senior / Staff Engineer, DEX Trading System

[← 回到 OKX 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `68 / 100`
>
> `結論`: DEX 交易系統的 Senior / Staff Java. 5+ 年後端與高可用排錯對得上, 硬性另要求理解區塊鏈交易, 智能合約互動與 DeFi 交易機制, 履歷沒有.
>
> `符合的部分`:
>
> - 年資: JD 提到 `5` 年級距, 履歷 12+ 年軟體工程, 碩士 CS.
> - Java: Change Healthcare 約 4.5 年 (Spring Boot / MVC / Batch / Data).
> - 大規模高可用: ByteDance 錢包資料層全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO.
> - 錢包與交易一致性: ByteDance 錢包資料層的對帳, 交易一致性與跨資料中心交易資料備援; 另有清算結算服務重試造成鎖競爭事故的排查.
> - 資料庫與快取: MySQL / PostgreSQL, Redis, MongoDB / DynamoDB, 以 user id (少數 order id) 分片.
> - 可靠性: DataDog / Prometheus / Grafana, Jaeger, on-call, SLO / SLA 與事故處理.
>
> `不符合的部分`:
>
> - 硬性的區塊鏈交易, 智能合約與 DeFi 交易機制: 沒有.
> - Java 是近年第二語言.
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
| 職稱 (Title) | Senior / Staff Engineer, DEX Trading System |
| 部門 (Department) | Engineering |
| 角色類型 (Role Type) | `ic` · `internal` · `crypto` |
| 分軌 (Track) | `business` (產品與應用開發) |
| 職級 (Level) | Senior / Staff |
| 地點 (Location) | 新加坡 (官方地點: Singapore, Singapore) |
| 職缺編號 (Job Post ID) | `8034335003` |
| 原始連結 (Original Link) | [官方頁](https://job-boards.greenhouse.io/okx/jobs/8034335003) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 5 年 |
| 學歷要求 (Min Qualification) | 未明示 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 發佈日期 (Posted) | 2026-10-16 |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

原文摘要: OKX will be prioritising applicants who have a current right to work in Singapore, and do not require OKX's sponsorship of a visa At OKX, we believe that the future will be reshaped by crypto, and ultimately contribute to every individual's freedom. OKX is a leading crypto exchange, and the developer of OKX Wallet, giving millions access to crypto trading and decentralized crypto applications (dAp

## 崗位職責 (Responsibilities)

原文:

- Design and develop backend services for quote aggregation, order management, transaction orchestration, and execution tracking.
- Build reliable integrations with DEX protocols, liquidity sources, blockchain RPC providers, and indexing services. Define clear order and transaction state models, with robust handling of retries, duplicate requests, partial failures, and recovery.
- Ensure trading services remain reliable under high concurrency, traffic spikes, and degraded external dependencies.
- Implement appropriate rate limiting, concurrency controls, resource isolation, and graceful degradation.
- Optimize database access, transaction boundaries, caching, and asynchronous processing. Establish monitoring, alerting, load testing, and incident-response practices for critical trading flows.
- Support trading workflows across multiple blockchain ecosystems. Handle transaction submission, confirmation tracking, failed or dropped transactions, and chain reorganizations.
- Build data synchronization and reconciliation mechanisms to maintain consistency between backend records and on-chain execution.
- Translate product requirements into practical technical designs and production-ready services.
- Own features through implementation, testing, rollout, and post-launch operation.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文:

- 5+ years of professional backend engineering experience, including ownership of production systems.
- Strong proficiency in Java and its backend ecosystem. Solid understanding of concurrency, distributed systems, relational databases, caching, and messaging systems.
- Experience building high-availability services and diagnosing performance or reliability issues in production.
- Understanding of blockchain transactions, smart contract interactions, and common DeFi trading mechanisms.
- Ability to independently drive a feature from technical design through production deployment. Strong ownership, sound engineering judgment, and effective cross-functional communication.

`加分要求 (Preferred)` — 原文:

- (官方頁未列)

`其他條件 (Other)`:

- 2026-12-07 以 Greenhouse 公開 board API 取回全文, 當日仍在列. `source` 寫 `greenhouse`.

## 我的對位敘事 (Positioning Angle)

主軸走 `大規模後端 + 資料層 + 微服務治理`. 以 ByteDance 的高流量與分片經驗為主, Java 以 Change Healthcare 的 Spring 生態補足. 業務領域承認是新領域, 用快速學習與 code review / RFC 習慣對位.
