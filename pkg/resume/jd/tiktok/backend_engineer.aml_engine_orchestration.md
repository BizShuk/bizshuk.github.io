---
company: "TikTok"
title: "Backend Engineer , AML Engine Orchestration"
department: "R&D"
role_type: ic
role_facing: internal
domain: ml_infra
job_post_id: "7542714368766396680"
url: "https://lifeattiktok.com/search/7542714368766396680"
source: direct
posted: null
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: 3
education: bachelor_cs
score: 72
status: not_applied
status_updated: 2026-12-07
---
# TikTok - Backend Engineer , AML Engine Orchestration

[← 回到 TikTok 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `72 / 100`
>
> `結論`: AML 引擎編排後端 (非 Senior 版). Go, 大規模多租戶系統對得上. 加分的 Kubernetes / Yarn / Flink 排程與 VeRL / vLLM / Ray 是缺口. 庫內已有 Senior 版 (ByteDance MCF, 74).
>
> `符合的部分`:
>
> - 年資: JD 提到 `3` 年級距, 履歷 12+ 年軟體工程, 碩士 CS.
> - Go: ByteDance 2023-2026 的主語言, 搭配 Kitex / gRPC 微服務.
> - 大規模高可用: ByteDance 錢包資料層全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO.
> - 可靠性: DataDog / Prometheus / Grafana, Jaeger, on-call, SLO / SLA 與事故處理.
> - 跨機房: ByteDance 跨資料中心備援框架與 EU 資料遷移, 受限資源下擴容約 `50%`.
> - AI: 2026/06 起的個人 Agent SDK, voice agent 原型與 iOS 工具 App (個人專案, 非生產).
>
> `不符合的部分`:
>
> - 大規模排程系統 (Kubernetes, Yarn, Flink): Kubernetes 只到部署.
> - VeRL, vLLM, Ray, TFX: 沒有.
> - 3+ 年門檻, 職級可能低於 Senior 版.
>
> `風險與紅旗`:
>
> - 前雇主回聘: 2026/08 才離開 ByteDance (TikTok PTE. LTD.) 的錢包資料層. 庫內既有 ByteDance 檔已註記這是投遞必問 (回聘資格, 能否回原 BU, 職級與薪資錨點); 庫內與記憶沒有明文的冷卻期規定, 要先問 HR 或前主管.
> - TikTok 職稱多半不標職級, 實際級別要問.
> - 庫內 bytedance/senior_backend_engineer.aml_engine_orchestration.md 是同團隊的 Senior 版, 優先那檔.
>
> `投遞前必問`:
>
> - 回聘資格, 冷卻期與職級薪資錨點.
> - 實際職級與所屬團隊.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | TikTok |
| 職稱 (Title) | Backend Engineer , AML Engine Orchestration |
| 部門 (Department) | R&D |
| 角色類型 (Role Type) | `ic` · `internal` · `ml_infra` |
| 分軌 (Track) | `infra` (平台, 基礎設施, 可靠性或資料平台工程) |
| 職級 (Level) | 未標 (3+ 年) |
| 地點 (Location) | 新加坡 |
| 職缺編號 (Job Post ID) | `7542714368766396680` |
| 原始連結 (Original Link) | [官方頁](https://lifeattiktok.com/search/7542714368766396680) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 3 年 |
| 學歷要求 (Min Qualification) | 資訊相關學士 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 發佈日期 (Posted) | 未標 |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

官方頁未另寫團隊介紹, 見職責原文.

## 崗位職責 (Responsibilities)

原文:

- The mission of our AML team is to push next-generation machine learning algorithms and platforms for the recommendation system, ads ranking and search ranking in our company. We also drive substantial impact on core businesses of the company.
- Resource Efficiency Optimization in Distributed Orchestration and Scheduling: 
- Develop and extend distributed orchestration frameworks within the Kubernetes/Godel ecosystem. Select appropriate frameworks based on different business scenarios, and optimize cluster utilization and load balancing strategies according to the specific characteristics of each scenario;
- Integrate and expand AutoScaling and automatic parallelization capabilities for various models and tasks. Employ load modeling and analytic methods for different models to automatically optimize resource requests, achieving large-scale improvements in resource usage efficiency and global optimality;
- Responsible for preemption and re-scheduling mechanisms for services with different prioritties, and manage automatic resource multiplexing across different clusters and resource types; handle scheduling and load adaptation across multi-datacenter, multi-region, and multi-cloud environments.
- Building Training System Architecture for Next-Generation Ultra-Large and Ultra-Deep Recommendation Models:
- Develop a flexible, elastic and robust distributed training runtime focused on hyper-scaled embeddings and large-scale GPU training;
- Design and optimize distributed computing APIs and runtimes geared towards future recommendation and ads model paradigms (e.g., reinforcement learning, fine-tuning and/or distillation);
- Collaborate with platform teams to enhance the diagnosability and usability of distributed training systems.
- Constructing Online Orchestration Architecture for Next-Generation Recommendation Systems:
- Build a robust distributed model inference architecture for online learning scenarios involving hyper-scaled embeddings;
- Optimize the usability of online recommendation and ads model architectures and MLops workflows.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文:

- Bachelor's degree or above, majoring in Computer Science, Engineering or related fields.
- Strong programming and coding experience with at least one modern language such as Golang, Python.
- Experience contributing to the large scale distributed systems, multi-tenant systems (architecture, reliability and scaling).
- Strong analytical abilities and problem solving.
- Good communication, self-motivation, engineering practice, documentation, etc.
- At least 3 years of relevant experience.

`加分要求 (Preferred)` — 原文:

- Familiar with large-scale distributed scheduling systems like Kubernetes, Yarn, Flink and/or Spark
- Familiar with opensourced orchestration frameworks like VeRL, vLLM, Ray or TFX, etc.

`其他條件 (Other)`:

- 2026-12-07 以 lifeattiktok.com 公開職缺 API 取回全文, 當日仍在列. `source` 寫 `direct`.

## 我的對位敘事 (Positioning Angle)

主軸走 `共用框架 + 跨機房備援 + 可觀測性 + 容量規劃`. Kubernetes 與 Terraform 只講部署使用, 不主張平台或叢集所有權.
