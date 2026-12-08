---
company: "TikTok"
title: "Backend Engineer - TikTok DataStore Sync (Singapore)"
department: "Backend"
role_type: ic
role_facing: internal
domain: null
job_post_id: "7551236931867494664"
url: "https://lifeattiktok.com/search/7551236931867494664"
source: direct
posted: null
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: null
education: bachelor_cs
score: 82
status: not_applied
status_updated: 2026-12-07
---
# TikTok - Backend Engineer - TikTok DataStore Sync (Singapore)

[← 回到 TikTok 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `82 / 100`
>
> `結論`: TikTok DataStore Sync (資料儲存同步). MySQL / Redis / MQ, 分散式非同步高可用, 履歷的跨資料中心資料備援框架是直接對位. 扣分是職級不明, 可能偏中階.
>
> `符合的部分`:
>
> - Go: ByteDance 2023-2026 的主語言, 搭配 Kitex / gRPC 微服務.
> - Java: Change Healthcare 約 4.5 年 (Spring Boot / MVC / Batch / Data).
> - 大規模高可用: ByteDance 錢包資料層全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO.
> - 資料庫與快取: MySQL / PostgreSQL, Redis, MongoDB / DynamoDB, 以 user id (少數 order id) 分片.
> - 訊息系統: Kafka, RocketMQ / RabbitMQ, AWS SQS / SNS.
> - 跨機房: ByteDance 跨資料中心備援框架與 EU 資料遷移, 受限資源下擴容約 `50%`.
>
> `不符合的部分`:
>
> - 職稱不標職級, 硬性像中階.
> - 若職責偏底層儲存引擎複製協定, 履歷只有資料層與備援框架.
>
> `風險與紅旗`:
>
> - 前雇主回聘: 2026/08 才離開 ByteDance (TikTok PTE. LTD.) 的錢包資料層. 庫內既有 ByteDance 檔已註記這是投遞必問 (回聘資格, 能否回原 BU, 職級與薪資錨點); 庫內與記憶沒有明文的冷卻期規定, 要先問 HR 或前主管.
> - TikTok 職稱多半不標職級, 實際級別要問.
>
> `投遞前必問`:
>
> - 回聘資格, 冷卻期與職級薪資錨點.
> - 實際職級與所屬團隊.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | TikTok |
| 職稱 (Title) | Backend Engineer - TikTok DataStore Sync (Singapore) |
| 部門 (Department) | Backend |
| 角色類型 (Role Type) | `ic` · `internal` · `null` |
| 分軌 (Track) | `infra` (平台, 基礎設施, 可靠性或資料平台工程) |
| 職級 (Level) | 未標 |
| 地點 (Location) | 新加坡 |
| 職缺編號 (Job Post ID) | `7551236931867494664` |
| 原始連結 (Original Link) | [官方頁](https://lifeattiktok.com/search/7551236931867494664) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未明示 |
| 學歷要求 (Min Qualification) | 資訊相關學士 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 發佈日期 (Posted) | 未標 |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

官方頁未另寫團隊介紹, 見職責原文.

## 崗位職責 (Responsibilities)

原文:

- The TikTok DataStore Sync Team is responsible for solving compliance, reliability, efficiency, and usability issues related to TikTok's DataStore sync in overseas multi DC environments. Our goal is to build an ideal architecture for TikTok's global data distribution. In this team, you will have the opportunity to develop cross compliance data transmission components that can transmit hundreds of millions of messages per second and thousands of GB flow, constantly facing challenges of high concurrency and throughput. If you are interested in this, then you are welcome to join.
- Participate in the research and development, architecture evolution, stability building, operation and maintenance of DES-MQ, TT-DTS and other products
- Solving issues related to data transmission compliance, reliability, efficiency, and usability for TikTok in a global environment
- Analyzed and researched industry-leading DataStore sync solutions, and  built an idealized architecture suitable for TikTok's global data distribution

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文:

- Bachelor's degree or above in computer science or software engineering.
- Proficiency in one or more programming languages (Java/Golang/Python, etc.) with good coding habits and style.
- Familiar with common open-source distributed middleware and components such as MySQL, Redis, and message queues (MQ).
- Understand the design principles of distributed system architecture, including but not limited to service-oriented, asynchronous, highly available, and scalable approaches.

`加分要求 (Preferred)` — 原文:

- Possess good teamwork and communication skills, be positive and optimistic, and demonstrate a strong sense of responsibility.
- Preferable to have research and development experience in high-traffic and high-concurrency server systems.

`其他條件 (Other)`:

- 2026-12-07 以 lifeattiktok.com 公開職缺 API 取回全文, 當日仍在列. `source` 寫 `direct`.

## 我的對位敘事 (Positioning Angle)

主軸走 `共用框架 + 跨機房備援 + 可觀測性 + 容量規劃`. Kubernetes 與 Terraform 只講部署使用, 不主張平台或叢集所有權.
