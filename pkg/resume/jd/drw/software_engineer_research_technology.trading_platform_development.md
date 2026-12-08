---
company: "DRW"
title: "Software Engineer - Research Technology"
department: "Trading Platform Development"
role_type: ic
role_facing: internal
domain: low_latency_trading
job_post_id: "8176064"
url: "https://job-boards.greenhouse.io/drweng/jobs/8176064"
source: greenhouse
posted: null
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: 2
education: bachelor_cs
score: 55
status: not_applied
status_updated: 2026-12-07
---
# DRW - Software Engineer - Research Technology

[← 回到 DRW 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `55 / 100`
>
> `結論`: DRW 新加坡 Trading Platform Development 的 Software Engineer - Research Technology (2026-09 發佈): 加入小團隊, 建置供量化研究員跑大規模事件資料運算的軟體平台: 以 C++ 實作原始交易所資料管線, 在 HPC 叢集上編排資料與運算管線並提升可靠性, 建置回測與模擬框架 (Python + C++ 整合), 支援模型訓練與部署. 要求 2+ 年大規模高效能系統經驗, 日常使用現代 C++ (>=17) 與 Python, 資料工程素養, 有服務技術使用者的平台經驗; Rust, Slurm / K8s / Ray / Spark, GPU 為加分. 履歷的平台, 資料管線, 叢集可靠性對得上, 缺口是 C++ (日常使用, 按 80% 計) 與 HPC 編排. 分軌: `infra`.
>
> `符合的部分`:
>
> - `2+ years of professional experience building large-scale, high-performance systems`: 12+ 年, 百萬 QPS 資料層.
> - `Strong CS fundamentals: data structures, algorithms, networking, OS, concurrency, system design`: LeetCode 與系統設計.
> - `Data engineering fluency ... operating pipelines`: 資料遷移與資料管線.
> - `Experience designing and operating services or platforms used by other technical users`: 內部平台與框架 (EventBus, Lambda framework).
> - `Comfortable supporting internal users and iterating on ergonomics`: 內部使用者支援.
> - `Demonstrated ability to ship production software safely and repeatedly`: CI/CD, 90% 測試覆蓋率.
> - `daily use of modern C++ (>=17) and Python expected`: 通用 Python 算命中; C++ 無實務, 按 80% 計.
> - Desirable 的 `job scheduling, resource management, retries, reliability`, Kubernetes: 有 GPU 排程與 K8s (部署使用).
>
> `不符合的部分`:
>
> - `Implement raw exchange data pipelines in modern C++`: 沒有 C++ 實務, 這是職責核心.
> - `Orchestrate ... pipelines on HPC clusters`, Slurm, Ray, Spark: 沒有具名工具.
> - `simulation frameworks tightly integrated with HFT/live trading platforms`: 沒有.
> - Desirable 的 Rust, GPU programming, ML/DL 框架: 沒有.
>
> `投遞前必問`:
>
> - C++ 在日常與面試的比重.
> - 平台規模 (資料量, 叢集).
> - 新加坡薪幅與獎金 (JD 未揭露).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | DRW (全球自營交易公司) |
| 職稱 (Title) | Software Engineer - Research Technology |
| 部門 (Department) | Trading Platform Development |
| 角色類型 (Role Type) | `ic` · `internal` · `low_latency_trading` |
| 分軌 (Track) | `infra` (研究平台: 原始交易所資料管線 (C++), HPC 叢集編排, 回測框架) |
| 地點 (Location) | 新加坡 (Singapore) |
| 職缺編號 (Job Post ID) | Greenhouse `8176064` |
| 原始連結 (Original Link) | [DRW careers (Greenhouse)](https://job-boards.greenhouse.io/drweng/jobs/8176064) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | `2` 年 |
| 學歷要求 (Min Qualification) | Bachelor’s degree in Computer Science or related (JD 或同類職缺一般條件) |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

Greenhouse 首次發佈 2026-09-07. 團隊建置研究者用的大規模運算平台, 與量化研究員直接合作.

## 崗位職責 (Responsibilities)

- Design, build, and maintain high-performance, scalable software and data systems used by quant researchers and trading teams.
- Implement raw exchange data pipelines in modern C++ and operate them at high-throughput scale.
- Orchestrate and improve reliability of data and compute pipelines on HPC clusters.
- Create ad-hoc computation frameworks and research tooling that let researchers slice, backtest, and iterate rapidly (Python + C++ integrations).
- Develop and maintain simulation frameworks tightly integrated with HFT/live trading platforms.
- Support training and deployment of quantitative models used in trading.
- Monitor, manage, and troubleshoot distributed platforms.
- Optimize codebases for performance, reliability, and resource efficiency across the full stack.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文:

- 2+ years of professional experience building large-scale, high-performance systems; daily use of modern C++ (>=17) and Python expected.
- Strong CS fundamentals: data structures, algorithms, networking, OS, concurrency, and system design.
- Data engineering fluency: designing schemas, choosing storage formats, understanding compression and I/O trade-offs, and operating pipelines that write and read hundreds of TB. Comfortable reasoning about columnar formats (Parquet / Arrow) or their equivalents in your domain (event logs, telemetry, replays).
- Experience designing and operating services or platforms used by other technical users in data-intensive environments.
- Comfortable supporting internal users and iterating on ergonomics and workflows.
- Demonstrated ability to ship production software safely and repeatedly, with an obsession for data driven quality.
- Excellent written and verbal communication; collaborative mindset and empathy

`加分要求 (Preferred)` — 原文:

- Rust experience alongside C++ and Python.
- Experience running compute at cluster scale: job scheduling, resource management, retries, and reliability. Slurm, Kubernetes, Ray, Spark, or custom internal schedulers all count.
- GPU programming experience.
- Familiarity with ML/Deep Learning frameworks.
- Prior finance or market-data experience, including low-level market connectivity.
- Historical network / packet processing (telco, network appliances, packet-capture replay infrastructure) - any exposure.
- Deterministic simulation and replay systems (game engines, cell simulators, distributed-systems testing frameworks) - any exposure.
- Dev-productivity or platform-engineering for internal users (making other engineers or researchers faster and safer) - any exposure, including internship or open-source work.

`其他條件 (Other)`:

- `source` 寫 `greenhouse`, 2026-12-07 以 Greenhouse board API (`drweng`) 抓取, 當日仍列於職缺清單.
- 地點含新加坡: 新加坡 (Singapore).

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 現代 C++ (>=17) | 技能 | 按 80% 計; 補 C++ 並做資料管線練習 | 2-3 個月 |
| HPC 叢集 / Slurm / Ray | 工具 | 沒有; 以 GPU 排程類比 | 1-2 個月 |
| 交易所資料格式 | 領域 | 沒有 | 1-2 個月 |

`缺了會怎樣`: C++ 是日常語言, 面試必考, 無 C++ 實務篩選會被擋.

`怎麼補`: 最高槓桿動作: 先確認 C++ 比重, 若為核心則先補 C++.

`值不值得轉向`: 看情況. 平台與資料管線方向貼合, 但 C++ 是核心條件.

## 我的對位敘事 (Positioning Angle)

主軸走 `內部平台, 資料管線, 叢集排程 (GPU 推論), 可靠性`. Kubernetes 只算部署使用. Python 只說用在自動化與功能測試, 主力是 Go 與 Java, 不可主張 Python 生產開發. 不可寫 C++ 或 HPC 經驗.
