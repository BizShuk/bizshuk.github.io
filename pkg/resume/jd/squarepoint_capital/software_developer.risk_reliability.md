---
company: "Squarepoint Capital"
title: "Software Developer - Risk Reliability"
department: "Risk, Technology"
role_type: ic
role_facing: internal
domain: low_latency_trading
job_post_id: "5384579"
url: "https://www.squarepoint-capital.com/opportunity-details?id=5384579"
source: greenhouse
posted: null
expiry: null
fetched: 2026-12-06
created: 2026-12-06
min_years: 4
education: bachelor_cs
score: 53
status: not_applied
status_updated: 2026-12-06
---
# Squarepoint Capital - Software Developer - Risk Reliability

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-06, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `53 / 100`
>
> `結論`: Squarepoint Risk 團隊的可靠性軟體工程師, 新加坡在地點內. 團隊負責部位管理, 損益計算, 庫存 / locate 與內部訂單路由, 這一檔的日常是建置全公司的可觀測性, 功能 / 效能迴歸防範與作業自動化平台, 並在營業時間每週約一天輪 L2 支援. 年資, Linux, 自動化工具, 事故處理與 Preferred 的 Kafka / PostgreSQL 對得上; 硬性要求的 Python 開發在履歷只是腳本層級, L2 支援也只是部分覆蓋. 分軌: `infra`.
>
> `符合的部分`:
>
> - `4+ years` in Software Engineering, Software Reliability, or similar, with hands-on software development: 12+ 年軟體工程, 含生產系統與 on-call.
> - `Linux environment`: 長期 Linux 使用與 Droi 底層工作.
> - `Automation and Tooling: developing automation tools and implementing configuration management`: 自製共享框架, Ansible, CI/CD, 以及把重複維運做成工具的經驗.
> - `Problem-solving`, `communication`, `adaptability`: 跨團隊推動, 生產事故追查, 快節奏環境 (ByteDance, TSMC).
> - Preferred 的 `Kafka`: 生產經驗.
> - Preferred 的 `PostgreSQL`: 有實務.
> - Preferred 的 `Kubernetes`: 只算部署使用, 不可主張擁有權, 只能當弱加分.
> - 學士與碩士符合.
> - 職責中的健康檢查平台, 基準測試自動化, 事故根因與改善, 與履歷的可觀測性, 測試與 on-call 方向接近.
>
> `不符合的部分`:
>
> - `Experience of developing in Python`: Python 只用在腳本與簡單功能測試, 沒有 Python 生產開發經驗, 不可主張.
> - `providing L2 support` 寫在年資要求裡: 有生產 on-call 與事故處理, 但不是正式 L2 支援輪值職務, 算部分覆蓋.
> - Risk 平台領域 (部位, 損益, 庫存, 內部路由) 與高頻交易資料沒有經驗.
> - Preferred 的 `AMPS`, `Slurm`, `Clickhouse`, `KDB/q` 沒有.
> - 無金融交易領域經驗.
>
> `投遞前必問`:
>
> - 是否接受 Go / Java 為主力、Python 用於自動化腳本, 還是 Python 開發為硬性過篩條件.
> - L2 支援是否限營業時間, 每週一天是否為新加坡時段, 交易時段壓力如何.
> - 新加坡薪幅與獎金 (JD 未揭露).
> - Greenhouse 顯示此職缺 earliest published 為 2023-09-25, 屬長期掛著的常設職缺, 要問是否仍在招新加坡名額.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Squarepoint Capital (全球量化投資機構) |
| 職稱 (Title) | Software Developer - Risk Reliability |
| 部門 (Department) | Risk, Technology |
| 角色類型 (Role Type) | `ic` · `internal` · `low_latency_trading` |
| 分軌 (Track) | `infra` (Risk 平台可靠性與作業自動化) |
| 地點 (Location) | Singapore, Montreal, London (含新加坡) |
| 職缺編號 (Job Post ID) | Greenhouse `5384579` |
| 原始連結 (Original Link) | [Squarepoint careers](https://www.squarepoint-capital.com/opportunity-details?id=5384579) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | `4` 年 |
| 學歷要求 (Min Qualification) | Bachelor’s degree in Computer Science or related subject |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-06) |
| 抓取日期 (Fetched) | 2026-12-06 |
| 建立日期 (Created) | 2026-12-06 |

## 團隊背景 (Team Context)

官方頁沒有顯示發佈日期 (`posted: null`). Greenhouse API 的 first_published 為 2023-09-25, updated_at 為 2026-10-28 (全站整批更新); 2026-12-06 以單筆 API 確認仍開. 工作包含建置通用健康檢查平台, 把基準測試的排程, 資源, 指標與 GitLab 整合做成平台, 以及 Jira 自助變更平台. 作業面上, 每位成員營業時間輪 L2, 平均每週一天, 當天事故優先於專案; 也負責尚未自動化的設定調整與歷史資料修正.

## 崗位職責 (Responsibilities)

- 建置並擴充全公司的可觀測性, 功能 / 效能迴歸防範, 以及作業流程自動化平台, 並在之上實作 Risk 子團隊所需的領域邏輯.
- Observability: 讓各團隊能用設定或外掛方式接入健康檢查.
- Preventing functional/performance regressions: 自動化基準測試 (排程, 硬體資源, 指標蒐集, 報告, GitLab 整合).
- Automation: 透過 Jira 入口申請設定變更, 核准後自動排程套用.
- Level-2 support: 營業時間輪值, 平均每週一天, 當天優先處理事故.
- Incident management: 根因分析並提出改善.
- Day-to-day operations: 在自動化完成前, 調整系統設定並修正資料庫中的歷史資料.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文:

- Bachelor’s degree in Computer Science or related subject.
- `4+ years` proven experience in Software Engineering, Software Reliability, or similar role with hands-on experience in software development and providing L2 support.
- Experience of developing in `Python`, and familiarity with version control systems such as git.
- Experience working in a Linux environment.
- Strong analytical and problem-solving skills; excellent communication and collaboration; ability to work in a fast-paced and dynamic environment.
- Experience developing automation tools and implementing configuration management.

`加分要求 (Preferred)` — 原文:

- Experience with `Kafka` or `AMPS`.
- Experience with `Kubernetes` or `Slurm`.
- Experience developing with `PostgreSQL`, `Clickhouse` or `KDB/q`.

`其他條件 (Other)`:

- `source` 寫 `greenhouse`, 2026-12-06 以 Greenhouse board API (`squarepointcapital`) 單筆職缺確認仍開.
- 地點含新加坡 (`loc=14634`).

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| `Experience of developing in Python` (硬性) | 技能 | Python 只用在腳本與簡單功能測試, 沒有 Python 生產開發經驗 | 6 個月以上, 且短期難以舉證 |
| 硬性的 L2 support 經驗 | 舉證 | 有 on-call 與事故處理, 但不是正式的 L2 支援輪值職務 | 難以把職涯改寫成支援 |
| Risk 領域 (部位, 損益, 庫存, 內部路由) 與交易資料 | 技能 | 沒有 | 不補 |
| Preferred 的 `Clickhouse` 或 `KDB/q` | 工具 | 沒有; Kafka 與 PostgreSQL 對得上 | 不補 |

`缺了會怎樣`: 自動化, 可觀測性, Linux, 事故處理與 Kafka 都對得上, 工作內容 (健康檢查平台, 基準測試自動化, Jira 自助流程) 也接近履歷的平台工程; 但硬性要求包含 Python 開發與 L2 支援, Python 是履歷篩的實質風險.

`怎麼補`: 最高槓桿的單一動作: 投遞前問招募人員是否接受 Go / Java 為主力、Python 只用在自動化腳本的候選人. 若 Python 是硬篩, 不值得把這檔當主力.

`值不值得轉向`: 只在想進交易公司做可靠性 / 平台自動化, 且對方願意放寬 Python 時才值得; 不建議為此轉向 Python 主力或 Risk 領域.

## 我的對位敘事 (Positioning Angle)

主軸走 `自動化工具, 可觀測性, 事故處理, Linux, Kafka, PostgreSQL`, 對上平台工程與 L2 的部分覆蓋. Python 的誠實說法是 `用在自動化與功能測試, 主力是 Go 與 Java`, 不可主張 Python 生產開發. Risk 領域承認沒做過, 用高流量, 高可用與資料一致性來類比, 不要說成交易風控系統經驗. 先問清楚語言門檻再投.
