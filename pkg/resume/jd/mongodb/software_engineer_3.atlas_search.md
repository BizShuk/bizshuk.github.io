---
company: "MongoDB"
title: "Software Engineer 3"
department: "Atlas Search"
role_type: ic
role_facing: internal
domain: null
job_post_id: "8092317"
url: "https://www.mongodb.com/careers/job/?gh_jid=8092317"
source: greenhouse
posted: 2026-08-06
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: 4
education: null
score: 50
status: not_applied
status_updated: 2026-12-10
---
# MongoDB - Software Engineer 3

[← 回到 MongoDB 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `50 / 100`
>
> `結論`: MongoDB Voyage 嵌入模型第三方推論交付 (模型伺服器效能調校, 打包, 部署), 是 ML 推論平台工程, 履歷只有 GPU 排程, 沒有模型服務經驗. 有結構性缺口, 見缺口分析, 投遞前要評估值不值得.
>
> `符合的部分`:
>
> - `Go`: Go 是近年主力語言 (ByteDance Kitex / gRPC 微服務).
> - `分散式系統與高流量`: ByteDance 錢包資料層: 全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO, 2x 負載測試.
> - `可靠度與事故處理`: 約 3.5 年 on-call, 99.99% SLO, Redis 單分片事故與連鎖故障, DB 鎖競爭事故追查.
> - `AWS`: AWS Solutions Architect Associate (2018), Change Healthcare 的 AWS 專案 (S3, Lambda, SQS, SNS, RDS) 與自寫 Lambda 框架.
> - `資料庫與快取`: MySQL / PostgreSQL / Redis / MongoDB / DynamoDB 實戰, 分片 (多以 user id), SQL 調校與索引設計.
>
> `不符合的部分`:
>
> - `GCP`: 履歷沒有 GCP 使用或認證, 只有 AWS Solutions Architect Associate.
> - `機器學習 / 模型訓練`: 履歷只有 GPU 推論排程 (TSMC), 沒有模型訓練或 ML 產品經驗.
> - `LLM 應用 (RAG, 評測, 微調)`: 個人專案用過 MCP 與 Google GenAI ADK, 沒有 RAG, 向量搜尋或 Agent 評測的生產經驗.
> - `Azure 雲端`: 履歷只有 Azure DevOps 流水線, 沒有 Azure 雲端服務實作.
> - `Python 作為主力`: 履歷 Python 只到腳本與簡單功能測試, 不可主張 Python 生產開發.
>
> `風險與紅旗`:
>
> - 澳洲工作權: 使用者是新加坡 PR, 不具澳洲工作權, 在澳洲工作需要雇主擔保簽證 (見 [job-sources/australia.md](../../job-sources/australia.md)).
> - 出勤安排 (原文): `We are looking to speak to candidates who are based in Sydney for our hybrid working model.`
> - 刊登日 2026-08-06 已超過 60 天, 但官方頁面抓取當日 (2026-12-10) 仍列出; 投遞前要確認仍開放.
>
> `投遞前必問`:
>
> - 簽證擔保意願與時程 (使用者是新加坡 PR, 無澳洲工作權).
> - 薪帶原文未公開, 投遞前要問範圍 (不主動提供期望或現職薪資).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | MongoDB |
| 職稱 (Title) | Software Engineer 3 |
| 部門 (Department) | Atlas Search |
| 角色類型 (Role Type) | `ic` · `internal` · `null` |
| 分軌 (Track) | `backend` |
| 職級 (Level) | Senior |
| 地點 (Location) | Sydney, Australia |
| 職缺編號 (Job Post ID) | `8092317` |
| 原始連結 (Original Link) | [Greenhouse](https://www.mongodb.com/careers/job/?gh_jid=8092317) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 4+ 年 (原文) |
| 學歷要求 (Min Qualification) | 未另寫學位門檻 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 2026-08-06 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

We’re looking for a Software Engineer 3 to help bring Voyage’s embedding models - used for semantic search, retrieval, and AI-native experiences; to the platforms and environments where customers already run their workloads, beyond first-party MongoDB Atlas. You’ll join the broader Search and AI Platform organization and collaborate closely with the engineers building Voyage’s first-party inference. Together, we’re extending that platform across cloud marketplaces, third-party inference providers, and self-managed deployments so customers get the same Voyage models, behaving consistently, wherever they choose to run them. As a Software Engine...

## 崗位職責 (Responsibilities)

- Port and tune the model server that runs Voyage embedding and reranking models: improving inference performance, consistency, and runtime behavior across environments
- Productionize new Voyage models for delivery beyond first-party Atlas, owning the packaging, configuration, and deployment workflows that get them running on AWS, Azure, GCP and more
- Design correctness, correlation, and performance validation that proves third-party deployments match first-party behavior
- Build operability into every surface: structured logging, metrics, diagnostics, and health checks with tools like Prometheus and OpenTelemetry
- Debug problems that span model servers, containers, deployment configuration, and partner cloud environments
- Work alongside Voyage's model-serving teams, and partner with GTM, SAs, TSEs, and strategic customers on the hardest external deployments

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求區:

- 4+ years building backend, infrastructure systems, CI and build tooling
- Strong software engineering skills in languages such as Python or Go, with an emphasis on performance and reliability
- Experience with cloud environments (AWS, Azure, or GCP), containers, and Kubernetes
- Comfortable debugging across the stack - code, runtime, model servers, configuration, and external dependencies
- Familiar with concepts in ML model serving and inference runtimes, even if not directly deploying models
- You communicate clearly and do well in ambitious, cross-team work
- Motivated to get Voyage's AI models running reliably wherever customers want them

`加分要求 (Preferred)` — 原文加分區:

- Experience productionizing or deploying ML model servers or inference runtimes (e.g., vLLM, Triton, TGI)
- Experience with observability stacks like Prometheus, Grafana, or OpenTelemetry
- Experience shipping software through cloud marketplaces or partner / self-managed channels
- Contributions to open-source infrastructure for ML serving or deployment

`其他條件 (Other)`:

- 地點 / 出勤: Sydney, Australia. 原文: `We are looking to speak to candidates who are based in Sydney for our hybrid working model.`
- 2026-12-10 由 Greenhouse 公開職缺 API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由規則式評分起算, 再依人工讀原文調整.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| GCP | 技能 | 做一個 GCP 上的小專案並考 ACE / Professional | 2-3 個月 |
| 機器學習 / 模型訓練 | 技能 | 補 ML 工程專案與模型服務 | 6-12 個月 |
| LLM 應用 (RAG, 評測, 微調) | 技能 | 做一個含 RAG 與評測的專案 | 2-4 個月 |
| Azure 雲端 | 技能 | 補 Azure 基礎與一個部署專案 | 1-2 個月 |
| Python 作為主力 | 技能 | 寫一個 Python 生產服務專案 | 3-6 個月 |

`缺了會怎樣`: 後端工程職缺, 主軸與履歷的 Go / Java 後端, 高流量與分散式系統同向. 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 維持 Go / Java 後端主線, 補該公司領域知識; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 視簽證與意願而定, 非主投.

## 我的對位敘事 (Positioning Angle)

主軸走 `Go + 分散式系統與高流量 + 可靠度與事故處理`. 不可主張: Python 生產開發 (只說用在腳本與簡單功能測試); GCP 經驗或認證; RAG, 向量搜尋, Agent 評測或模型訓練經驗; Kubernetes / Terraform 平台擁有權 (只有部署層). 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
