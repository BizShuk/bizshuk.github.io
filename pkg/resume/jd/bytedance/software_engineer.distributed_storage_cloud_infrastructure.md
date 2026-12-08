---
company: "ByteDance"
title: "Software Engineer (Distributed Storage), Cloud Infrastructure"
department: ""
role_type: ic
role_facing: internal
domain: null
job_post_id: "MCF-2026-2118222"
url: "https://www.mycareersfuture.gov.sg/job/information-technology/software-engineer-cloud-infrastructure-bytedance-440826658dd2ba4dcaf9031f0260361e"
source: mycareersfuture
posted: 2026-11-26
expiry: 2026-12-10
fetched: 2026-12-07
created: 2026-12-07
min_years: 3
education: bachelor_cs
score: 64
status: not_applied
status_updated: 2026-12-07
---
# ByteDance - Software Engineer (Distributed Storage), Cloud Infrastructure

[← 回到 ByteDance 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `64 / 100`
>
> `結論`: 分散式儲存 (雲基礎設施). Go / Java, Linux 多執行緒與網路程式對得上, 但硬性要精通儲存系統原理並有實作, 履歷是資料層使用方.
>
> `符合的部分`:
>
> - 年資: JD 提到 `3` 年級距, 履歷 12+ 年軟體工程, 碩士 CS.
> - Go: ByteDance 2023-2026 的主語言, 搭配 Kitex / gRPC 微服務.
> - Java: Change Healthcare 約 4.5 年 (Spring Boot / MVC / Batch / Data).
> - 大規模高可用: ByteDance 錢包資料層全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO.
> - 跨機房: ByteDance 跨資料中心備援框架與 EU 資料遷移, 受限資源下擴容約 `50%`.
> - Python: 腳本與簡單功能測試; 依規則通用 Python 要求算命中.
>
> `不符合的部分`:
>
> - 精通分散式儲存與計算的關鍵技術並有實作: 只有資料層與分片.
> - 加分的 HDFS / Ceph 等大型儲存: 沒有.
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
| 職稱 (Title) | Software Engineer (Distributed Storage), Cloud Infrastructure |
| 部門 (Department) | 未標 |
| 角色類型 (Role Type) | `ic` · `internal` · `null` |
| 分軌 (Track) | `infra` (平台, 基礎設施, 可靠性或資料平台工程) |
| 職級 (Level) | 未標 (3 年) |
| 地點 (Location) | 新加坡 |
| 職缺編號 (Job Post ID) | `MCF-2026-2118222` |
| 原始連結 (Original Link) | [官方頁](https://www.mycareersfuture.gov.sg/job/information-technology/software-engineer-cloud-infrastructure-bytedance-440826658dd2ba4dcaf9031f0260361e) |
| 薪酬 (Package) | SGD 11250-22500 / 月 (MCF 公開) |
| 最低年資 (Min Experience) | 3 年 |
| 學歷要求 (Min Qualification) | 資訊相關學士 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 發佈日期 (Posted) | 2026-11-26 |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

原文摘要: The Distributed Storage team is at the forefront of designing and developing innovative distributed storage systems. As key contributors, your role will involve a continuous drive to enhance system stability, scalability, functionality, and performance, aligning seamlessly with the ever-evolving landscape of business requirements. You'll be instrumental in formulating development goals by project

## 崗位職責 (Responsibilities)

原文:

- Design and develop innovative distributed storage systems;
- Continuously improve the storage system in terms of stability, scalability, functionality and performance according to business requirements;
- Formulate development goals according to the project schedule, write detailed design documents and be responsible for module implementation, performance tuning, and functional testing;
- Provide timely technical support for online applications, extract potential needs and points of optimization from them, and continuously optimize the system.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文:

- Bachelor's / Master's Degree in Computer Science or related major, with at least 3 years of relevant experience;
- Familiar with C++/Golang/Java/Python program development (at least one), pursue high-quality code and focus on code engineering quality;
- Familiar with Linux system, with high proficiency in multi-threading, network programming, and distributed development in any programming language;
- Strong understanding of storage system principles, proficient in key technologies of distributed storage and computing, and possess practical experience with them;
- Good at independent thinking, able to find problems proactively, and have systematic problem analysis and problem-solving skills.

`加分要求 (Preferred)` — 原文:

- Familiar with large-scale distributed storage system design and implementation, such as HDFS / Ceph / S3 / OSS / EBS;
- Contributor/Committer of the open-source community is a plus.

`其他條件 (Other)`:

- 2026-12-07 以 MyCareersFuture 公開 API 取回全文, 當日仍在列. `source` 寫 `mycareersfuture`.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 儲存系統實作 | 技能 | 讀 Raft 與 LSM-tree, 做一個小型 KV | 2-3 月 |
| 資料層對位 | 舉證 | 整理分片與跨機房備援的設計取捨 | 2 週 |

`缺了會怎樣`: 過篩機率中低; 若過篩, 面試會集中在上表缺口.

`怎麼補`: 讀 Raft 與 LSM-tree, 做一個小型 KV.

`值不值得轉向`: 可作為拉伸選項, 但不應排在 `80` 分以上的主投之前.

## 我的對位敘事 (Positioning Angle)

主軸走 `共用框架 + 跨機房備援 + 可觀測性 + 容量規劃`. Kubernetes 與 Terraform 只講部署使用, 不主張平台或叢集所有權.
