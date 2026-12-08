---
company: "Tower Research Capital"
title: "Machine Learning Engineer"
department: "Quantitative Research & Trading"
role_type: ic
role_facing: internal
domain: ml_infra
job_post_id: "7714667"
url: "https://www.tower-research.com/open-positions/?gh_jid=7714667"
source: greenhouse
posted: null
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: 2
education: bachelor_cs
score: 60
status: not_applied
status_updated: 2026-12-07
---
# Tower Research - Machine Learning Engineer

[← 回到 Tower Research Capital 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `60 / 100`
>
> `結論`: Tower Research 新加坡 / 香港 / 上海的 Machine Learning Engineer, 實質是 ML 研究平台工程: 建置支援大規模實驗, 模型訓練與模擬的基礎設施 (on-prem HPC 與多雲), 設計高吞吐 GPU 分散式訓練管線, 改善實驗管理, 模型版本, artifact 追蹤與資料血緣, 並做資源排程與可觀測性. 要求 2+ 年分散式系統, Python (乾淨, 可維護, 高效能), Linux HPC 或雲端, GPU 工作負載與主流 ML 框架. 履歷的分散式系統, 雲端, 可觀測性, GPU 推論排程可對應; 缺口是 ML 框架 (PyTorch / TensorFlow / JAX), 高效能 Python 與 HPC 叢集. 分軌: `infra`.
>
> `符合的部分`:
>
> - `2+ years of experience designing and building large-scale distributed systems`: 12+ 年, 高流量資料層與跨資料中心備援.
> - `Experience developing and operating applications on ... cloud platforms`: AWS 長期使用.
> - `Solid understanding of distributed computing concepts, resource management`: GPU 推論排程 (TSMC): n 個任務打包到 m 張 GPU, 完成一個就放入下一個.
> - `Strong troubleshooting skills ... cross-layer system issues`: 事故根因追查.
> - `Platform observability`: Prometheus, Grafana, Jaeger, EFK.
> - Preferred 的 `Docker, Kubernetes`: 以部署使用層級對應.
> - `Strong programming experience in Python`: 通用 Python 算命中; 但 `clean, maintainable, high-performance` 的高效能 Python 只按 60% 計.
>
> `不符合的部分`:
>
> - `GPU-based workloads and familiarity with modern ML frameworks (PyTorch, TensorFlow, JAX)`: 有 GPU 排程, 無框架使用經驗; 具名框架算缺口.
> - `high-performance Python`: 履歷 Python 為腳本層, 按 60% 計.
> - `Linux-based HPC clusters`, Slurm 類: 沒有 HPC.
> - 實驗追蹤, 模型版本, 資料血緣, 訓練管線: 沒有實作.
> - 量化金融與模擬系統領域 (Preferred).
>
> `投遞前必問`:
>
> - 此平台目前主要工作負載 (訓練, 回測, 模擬) 與規模.
> - Python 在面試的比重.
> - 新加坡有多少團隊成員, 還是主要在香港 / 上海.
> - 新加坡薪幅與獎金 (JD 未揭露).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Tower Research Capital (全球量化自營交易公司) |
| 職稱 (Title) | Machine Learning Engineer |
| 部門 (Department) | Quantitative Research & Trading |
| 角色類型 (Role Type) | `ic` · `internal` · `ml_infra` |
| 分軌 (Track) | `infra` (ML 研究平台: 分散式訓練, HPC / 雲端, 實驗管理) |
| 地點 (Location) | 新加坡 (Singapore), 香港, 上海 |
| 職缺編號 (Job Post ID) | Greenhouse `7714667` |
| 原始連結 (Original Link) | [Tower Research careers](https://www.tower-research.com/open-positions/?gh_jid=7714667) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | `2` 年 |
| 學歷要求 (Min Qualification) | Bachelor’s degree in Computer Science or related (JD 或同類職缺一般條件) |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

Greenhouse 首次發佈 2026-03-12, updated_at 2026-09-29. 部門 Quantitative Research & Trading, 與量化研究員直接合作, 把研究流程轉成平台功能.

## 崗位職責 (Responsibilities)

- Architecting and developing the next generation of Tower’s machine learning research platform, with an emphasis on scalability, reliability, observability, and reproducibility
- Building infrastructure that enables large-scale experimentation, model training, and simulation across on-premises HPC and multi-cloud environments
- Partnering closely with quantitative researchers to understand evolving research workflows and translate them into robust platform capabilities
- Designing and optimizing distributed training pipelines for high-throughput, GPU-accelerated workloads
- Improving experiment management, model versioning, artifact tracking, and data lineage to ensure transparent and reproducible research
- Developing tools and frameworks that streamline feature engineering, dataset generation, and large-scale backtesting
- Leading initiatives to improve compute efficiency, resource scheduling, and workload isolation across heterogeneous environments
- Enhancing platform observability, including metrics, logging, tracing, and debugging capabilities tailored to ML workloads
- Supporting rapid iteration by implementing features and fixes on tight timelines while maintaining high engineering standards
- Contributing to long-term architectural decisions that enable the platform to scale with increasing data volumes and model complexity

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文:

- 2+ years of experience designing and building large-scale distributed systems, ideally in support of research or data-intensive workloads
- Strong programming experience in Python, with a focus on writing clean, maintainable, and high-performance code
- Experience developing and operating applications on Linux-based HPC clusters and/or cloud platforms
- Solid understanding of distributed computing concepts, parallel processing, and resource management
- Experience with GPU-based workloads and familiarity with modern ML frameworks (e.g., PyTorch, TensorFlow, JAX)
- Experience optimizing data pipelines and handling large-scale structured and unstructured datasets
- Strong troubleshooting skills with the ability to debug complex, cross-layer system issues
- Ability to work independently in a fast-paced, research-driven environment
- Strong communication skills and experience collaborating directly with researchers or data scientists

`加分要求 (Preferred)` — 原文:

- Experience building internal ML platforms or research tooling at scale
- Familiarity with experiment tracking systems, workflow orchestration frameworks, and model lifecycle management
- Experience with containerization and orchestration technologies (e.g., Docker, Kubernetes)
- Exposure to quantitative finance, simulation systems, or other latency- and performance-sensitive domains

`其他條件 (Other)`:

- `source` 寫 `greenhouse`, 2026-12-07 以 Greenhouse board API (`towerresearchcapital`) 抓取, 當日仍列於職缺清單.
- 地點含新加坡: 新加坡 (Singapore), 香港, 上海.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| ML 框架 (PyTorch / TensorFlow / JAX) | 工具 | 沒有; 做一個小型分散式訓練練習 | 1-2 個月 |
| 高效能 Python | 技能 | 按 60% 計; 補 Python 效能剖析與向量化 | 1-2 個月 |
| HPC 叢集 / Slurm | 領域 | 沒有; 以 GPU 排程類比, 不可稱 HPC | 2-3 個月 |
| 實驗管理與資料血緣 | 技能 | 沒有實作; 可讀 MLflow 類設計 | 1 個月 |

`缺了會怎樣`: 具名 ML 框架與 HPC 都在要求中, 篩選時可能被視為不足.

`怎麼補`: 最高槓桿動作: 以 GPU 推論排程案例為核心, 並補一個小型分散式訓練與實驗追蹤練習.

`值不值得轉向`: 看情況. 平台工程方向與履歷相關, 但 ML 框架與 HPC 缺口明顯.

## 我的對位敘事 (Positioning Angle)

主軸走 `分散式系統, 資源排程 (GPU 推論), 可觀測性, 雲端基礎設施`. Kubernetes 只算部署使用. Python 只說用在自動化與功能測試, 主力是 Go 與 Java, 不可主張 Python 生產開發. 不可寫 HPC 叢集或 ML 訓練經驗.
