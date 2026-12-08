---
company: "TikTok"
title: "Backend Software Engineer, TikTok Data Ecosystem (Storage)"
department: "R&D"
role_type: ic
role_facing: internal
domain: null
job_post_id: "7274869496703224101"
url: "https://lifeattiktok.com/search/7274869496703224101"
source: direct
posted: null
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: 4
education: bachelor_cs
score: 66
status: not_applied
status_updated: 2026-12-07
---
# TikTok - Backend Software Engineer, TikTok Data Ecosystem (Storage)

[← 回到 TikTok 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `66 / 100`
>
> `結論`: TikTok Data Ecosystem 儲存後端. 4+ 年儲存領域開發, 分散式原理, Paxos / Raft 加分. 履歷是資料層與備援框架, 不是儲存引擎開發.
>
> `符合的部分`:
>
> - 年資: JD 提到 `4` 年級距, 履歷 12+ 年軟體工程, 碩士 CS.
> - Java: Change Healthcare 約 4.5 年 (Spring Boot / MVC / Batch / Data).
> - 大規模高可用: ByteDance 錢包資料層全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO.
> - 錢包與交易一致性: ByteDance 錢包資料層的對帳, 交易一致性與跨資料中心交易資料備援; 另有清算結算服務重試造成鎖競爭事故的排查.
> - 資料庫與快取: MySQL / PostgreSQL, Redis, MongoDB / DynamoDB, 以 user id (少數 order id) 分片.
> - 跨機房: ByteDance 跨資料中心備援框架與 EU 資料遷移, 受限資源下擴容約 `50%`.
>
> `不符合的部分`:
>
> - 4+ 年儲存領域相關開發: 資料存取層與備援框架算相鄰, 不是儲存系統本身.
> - Paxos / Raft: 沒有實作.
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
| 職稱 (Title) | Backend Software Engineer, TikTok Data Ecosystem (Storage) |
| 部門 (Department) | R&D |
| 角色類型 (Role Type) | `ic` · `internal` · `null` |
| 分軌 (Track) | `infra` (平台, 基礎設施, 可靠性或資料平台工程) |
| 職級 (Level) | 未標 (4+ 年) |
| 地點 (Location) | 新加坡 |
| 職缺編號 (Job Post ID) | `7274869496703224101` |
| 原始連結 (Original Link) | [官方頁](https://lifeattiktok.com/search/7274869496703224101) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 4 年 |
| 學歷要求 (Min Qualification) | 資訊相關學士 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 發佈日期 (Posted) | 未標 |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

官方頁未另寫團隊介紹, 見職責原文.

## 崗位職責 (Responsibilities)

原文:

- The TikTok Data Ecosystem Team has the vital role of crafting and implementing a storage solution for offline data in TikTok's recommendation system, which caters to more than a billion users. Their primary objectives are to guarantee system reliability, uninterrupted service, and seamless performance. They aim to create a storage and computing infrastructure that can adapt to various data sources within the recommendation system, accommodating diverse storage needs. Their ultimate goal is to deliver efficient, affordable data storage with easy-to-use data management tools for the recommendation, search, and advertising functions.
- Responsible for the design and development of distributed database Hbase-related components.
- Responsible for the design and development of single-node LSM engine Rocksdb-related components.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文:

- Bachelor's Degree or above, majoring in Computer Science, or related fields, with 4+ years of relevant development experience in the field with a strong programming ability, and proficiency in one of C/C++/Java;
- In-depth understanding of the architecture and principles of distributed systems;
- A willingness to tackle challenging problems without clear solutions, a strong enthusiasm for learning new technologies, and prior experience in managing large-scale data.

`加分要求 (Preferred)` — 原文:

- Embrace the use of open-source software, possess a track record of involvement in open-source projects, and demonstrate a keen enthusiasm for engaging with the latest and most advanced technologies.
- Exhibit knowledge in distributed consensus algorithms like Paxos/Raft.
- Show familiarity with distributed transaction models.
- Demonstrate proficiency in typical storage engines, including RocksDB, and have a deep understanding of the inner workings of Redis at the low-level code level.
- Display expertise in low-level aspects of operating systems, with a background in optimizing system performance for TCP/IP, I/O operations, and other critical component

`其他條件 (Other)`:

- 2026-12-07 以 lifeattiktok.com 公開職缺 API 取回全文, 當日仍在列. `source` 寫 `direct`.

## 我的對位敘事 (Positioning Angle)

主軸走 `共用框架 + 跨機房備援 + 可觀測性 + 容量規劃`. Kubernetes 與 Terraform 只講部署使用, 不主張平台或叢集所有權.
