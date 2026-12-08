---
company: "ByteDance"
title: "Site Reliability Engineer - Machine Learning Systems (Singapore)"
department: ""
role_type: ic
role_facing: internal
domain: ml_infra
job_post_id: "MCF-2026-2118662"
url: "https://www.mycareersfuture.gov.sg/job/information-technology/site-reliability-engineer-machine-learning-systems-bytedance-c5d8469045cc71fb2598a1a33b12267d"
source: mycareersfuture
posted: 2026-11-26
expiry: 2026-12-10
fetched: 2026-12-07
created: 2026-12-07
min_years: 1
education: bachelor_cs
score: 48
status: not_applied
status_updated: 2026-12-07
---
# ByteDance - Site Reliability Engineer - Machine Learning Systems (Singapore)

[← 回到 ByteDance 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `48 / 100`
>
> `結論`: ML 系統 SRE. 硬性要 Kubernetes 與容器的實作和 1 年以上營運, 加分是大規模 ML 分散式與 GPU 伺服器維運. Kubernetes 只到部署.
>
> `符合的部分`:
>
> - Go: ByteDance 2023-2026 的主語言, 搭配 Kitex / gRPC 微服務.
> - 大規模高可用: ByteDance 錢包資料層全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO.
> - 跨機房: ByteDance 跨資料中心備援框架與 EU 資料遷移, 受限資源下擴容約 `50%`.
> - 容器: Docker 與 Kubernetes, 只到部署使用.
> - Python: 腳本與簡單功能測試; 依規則通用 Python 要求算命中.
>
> `不符合的部分`:
>
> - Kubernetes 營運: 只到部署.
> - ML 分散式系統與 GPU 伺服器維運: 只有 TSMC 5 個月推論排程.
>
> `風險與紅旗`:
>
> - 前雇主回聘: 2026/08 才離開 ByteDance (TikTok PTE. LTD.) 的錢包資料層. 庫內既有 ByteDance 檔已註記這是投遞必問 (回聘資格, 能否回原 BU, 職級與薪資錨點); 庫內與記憶沒有明文的冷卻期規定, 要先問 HR 或前主管.
> - MCF 上 ByteDance 常以同名職缺開兩個薪帶 (例如 13000 與 22500 上限), 本檔取高薪帶版本.
> - 薪帶 11250-22500, 年資 1, 職級可能很寬.
>
> `投遞前必問`:
>
> - 回聘資格, 冷卻期與職級薪資錨點.
> - MCF 兩個薪帶對應的實際職級.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | ByteDance |
| 職稱 (Title) | Site Reliability Engineer - Machine Learning Systems (Singapore) |
| 部門 (Department) | 未標 |
| 角色類型 (Role Type) | `ic` · `internal` · `ml_infra` |
| 分軌 (Track) | `infra` (平台, 基礎設施, 可靠性或資料平台工程) |
| 職級 (Level) | 未標 (1 年) |
| 地點 (Location) | 新加坡 |
| 職缺編號 (Job Post ID) | `MCF-2026-2118662` |
| 原始連結 (Original Link) | [官方頁](https://www.mycareersfuture.gov.sg/job/information-technology/site-reliability-engineer-machine-learning-systems-bytedance-c5d8469045cc71fb2598a1a33b12267d) |
| 薪酬 (Package) | SGD 11250-22500 / 月 (MCF 公開) |
| 最低年資 (Min Experience) | 1 年 |
| 學歷要求 (Min Qualification) | 資訊相關學士 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 發佈日期 (Posted) | 2026-11-26 |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

官方頁未另寫團隊介紹, 見職責原文.

## 崗位職責 (Responsibilities)

原文:

- The ByteDance Large Model Team is committed to developing the most advanced AI large model technology in the industry, becoming a world-class research team, and contributing to technological and social development. The Large Model Team has a long-term vision and determination in the field of AI, with research directions covering NLP, CV, speech, and other areas. Relying on the abundant data and computing resources of the platform, the team has continued to invest in relevant fields and has launched its own general large model, providing multi-modal capabilities.
- The Machine Learning (ML) System sub-team combines system engineering and the art of machine learning to develop and maintain massively distributed ML training and inference system/services around the world, providing high-performance, highly reliable, scalable systems for LLM/AIGC/AGI.
- In our team, you'll have the opportunity to build the large scale heterogeneous system integrating with GPU/NPU/RDMA/Storage and keep it running steadily and reliably, enrich your expertise in coding, performance analysis and distributed system, and be involved in the decision-making process. You'll also be part of a global team with members from the United States, China and Singapore working collaboratively towards unified project direction.
- Responsible for ensuring our ML systems are operating and running efficiently for large model deployment, training, evaluation, and inference
- Responsible for the stability of offline tasks/services in multi-data center, multi-region, and multi-cloud scenarios
- Responsible for resource management and planning, cost and budget, including computing and storage resources
- Responsible for global system disaster recovery, cluster machine governance, stability of business services, resource utilisation improvement and operation efficiency improvement
- Build software tools, products and systems to monitor and manage the mL infrastructure and services efficiently
- Be part of the global team roster that ensures system and business on-call support

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文:

- Bachelor's degree or above, majoring in Computer Science, computer engineering or related fields;
- Strong proficiency in at least one programming languages such as Go/Python/Shell in Linux environment;
- Strong hands-on experience with Kubernetes and containers skills, and have more than 1 year of relevant operation and maintenance experience;

`加分要求 (Preferred)` — 原文:

- Engage in the operation and maintenance of large-scale ML distributed system;
- Experience in operation and maintenance of GPU servers
- Possess excellent logical analysis ability, able to reasonably abstract and split business logic, a strong sense of responsibility, good learning ability, communication ability, self-driven and good team spirit;
- Have good documentation principles and habits to be able to write and update workflow and technical documentation as required on time.

`其他條件 (Other)`:

- 2026-12-07 以 MyCareersFuture 公開 API 取回全文, 當日仍在列. `source` 寫 `mycareersfuture`.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| K8s 營運 | 技能 | 不可主張 | 6 月以上 |
| ML 系統 | 技能 | 不建議轉向 | 6 月以上 |

`缺了會怎樣`: 硬性條件缺口多, 過履歷篩選的機率低, 投遞效益不高.

`怎麼補`: 不可主張.

`值不值得轉向`: 不值得為此轉向, 列入參考即可.

## 我的對位敘事 (Positioning Angle)

主軸走 `on-call + SLO / SLA + 事故排查 + 容量壓測`. 誠實說明不是專職 SRE, 以後端工程師的可靠性實踐對位; Kubernetes 只講部署.
