---
company: "ByteDance"
title: "Software Engineer, Messaging Middleware - Infrastructure"
department: ""
role_type: ic
role_facing: internal
domain: null
job_post_id: "MCF-2026-2118234"
url: "https://www.mycareersfuture.gov.sg/job/information-technology/software-engineer-messaging-middleware-infrastructure-bytedance-a3fcecc2ea3c29bf231f217dfa686c26"
source: mycareersfuture
posted: 2026-11-26
expiry: 2026-12-10
fetched: 2026-12-07
created: 2026-12-07
min_years: 3
education: null
score: 74
status: not_applied
status_updated: 2026-12-07
---
# ByteDance - Software Engineer, Messaging Middleware - Infrastructure

[← 回到 ByteDance 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `74 / 100`
>
> `結論`: 訊息中介軟體. Go, 大規模高可用分散式, Kafka 熟悉, 效能分析, 履歷對得上. 缺口是 MQ 系統本身的開發 (而非使用).
>
> `符合的部分`:
>
> - Go: ByteDance 2023-2026 的主語言, 搭配 Kitex / gRPC 微服務.
> - 大規模高可用: ByteDance 錢包資料層全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO.
> - 訊息系統: Kafka, RocketMQ / RabbitMQ, AWS SQS / SNS.
> - 跨機房: ByteDance 跨資料中心備援框架與 EU 資料遷移, 受限資源下擴容約 `50%`.
> - 效能: `2x` 流量壓測 (單資料中心 `2M QPS`), 容量規劃與擴容.
> - Python: 腳本與簡單功能測試; 依規則通用 Python 要求算命中.
>
> `不符合的部分`:
>
> - MQ 系統研發: 履歷是 Kafka / RocketMQ 的使用方.
> - 作業系統與網路底層: 一般水準.
>
> `風險與紅旗`:
>
> - 前雇主回聘: 2026/08 才離開 ByteDance (TikTok PTE. LTD.) 的錢包資料層. 庫內既有 ByteDance 檔已註記這是投遞必問 (回聘資格, 能否回原 BU, 職級與薪資錨點); 庫內與記憶沒有明文的冷卻期規定, 要先問 HR 或前主管.
> - MCF 上 ByteDance 常以同名職缺開兩個薪帶 (例如 13000 與 22500 上限), 本檔取高薪帶版本.
>
> `投遞前必問`:
>
> - 回聘資格, 冷卻期與職級薪資錨點.
> - MCF 兩個薪帶對應的實際職級.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | ByteDance |
| 職稱 (Title) | Software Engineer, Messaging Middleware - Infrastructure |
| 部門 (Department) | 未標 |
| 角色類型 (Role Type) | `ic` · `internal` · `null` |
| 分軌 (Track) | `infra` (平台, 基礎設施, 可靠性或資料平台工程) |
| 職級 (Level) | 未標 (3 年) |
| 地點 (Location) | 新加坡 |
| 職缺編號 (Job Post ID) | `MCF-2026-2118234` |
| 原始連結 (Original Link) | [官方頁](https://www.mycareersfuture.gov.sg/job/information-technology/software-engineer-messaging-middleware-infrastructure-bytedance-a3fcecc2ea3c29bf231f217dfa686c26) |
| 薪酬 (Package) | SGD 11250-22500 / 月 (MCF 公開) |
| 最低年資 (Min Experience) | 3 年 |
| 學歷要求 (Min Qualification) | 未明示 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 發佈日期 (Posted) | 2026-11-26 |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

原文摘要: The messaging middleware team is tasked with the exploration and advancement of a messaging platform, overseeing the Message Queue systems for various products, including ByteDance and other business-related products. Our scope extends to handling a data scale that sets an industry standard. The team has independently created the BMQ message queue, employing a storage and computing architecture se

## 崗位職責 (Responsibilities)

原文:

- Responsible for the development of messaging platform;
- Responsible for the development of the next generation computing and storage separation architecture on a trillion-level messaging platform;
- Responsible for cost optimization, stability improvement and performance improvement of the system;
- Responsible for analyzing business requirements and expanding the features of the messaging platform.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文:

- A proficient software developer skilled in at least one general purpose programming language, such as C/C++/Go/Python;
- Familiar with operating system, network, computer architecture and other related knowledge;
- Experience in developing large-scale, high-performance and highly available distributed systems;
- Familiar with at least one of these MQ systems or other similar systems (e.g. - Distributed streaming processing platform Kafka, real-time distributed messaging platform NSQ, high-performance distributed messaging and streaming platform RocketMQ, distributed messaging system Pulsar, etc.);
- Experience in system performance analysis and optimization.

`加分要求 (Preferred)` — 原文:

- (官方頁未列)

`其他條件 (Other)`:

- 2026-12-07 以 MyCareersFuture 公開 API 取回全文, 當日仍在列. `source` 寫 `mycareersfuture`.

## 我的對位敘事 (Positioning Angle)

主軸走 `共用框架 + 跨機房備援 + 可觀測性 + 容量規劃`. Kubernetes 與 Terraform 只講部署使用, 不主張平台或叢集所有權.
