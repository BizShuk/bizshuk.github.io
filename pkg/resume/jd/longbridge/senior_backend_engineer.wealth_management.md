---
company: "Longbridge"
title: "Senior Backend Engineer (Golang)"
department: "Wealth Management"
role_type: ic
role_facing: internal
domain: null
job_post_id: "4450692961"
url: "https://www.linkedin.com/jobs/view/4450692961"
source: direct
posted: 2026-11-23
expiry: null
fetched: 2026-12-04
created: 2026-12-04
min_years: 5
education: null
score: 75
status: not_applied
status_updated: 2026-12-04
---
# Longbridge - Senior Backend Engineer (Golang)

[← 回到 Longbridge 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-04, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `75 / 100`
>
> `結論`: 財富管理平台的 Senior 後端, 做投資組合, 資產配置, NAV / 績效計算與再平衡, 並探索 AI Agent 在投顧場景的應用. 硬性是 `5+ 年`後端且其中 `2+ 年 Go`, 微服務與高併發, 資料結構與設計模式, Linux, 以及英文. Go 年資履歷沒有標數字, 但 ByteDance 2023/01-2026/08 的錢包資料層是 Go 微服務, 足以對上 2 年的門檻, 面試仍會追問深度. 財富管理, 資產管理或投資產品是加分項, 履歷沒有, 這是主要領域缺口. 分數與同庫 [ByteDance AML](../bytedance/senior_backend_engineer.aml_engine_orchestration.md) (`74`), [DBS Consumer Banking Backend](../dbs/senior_associate_backend_developer.consumer_banking.md) (`74`) 對齊: 硬性語言與分散式達標, 扣在領域.
>
> `符合的部分`:
>
> - `5+ 年`後端, 含高效能服務端架構: 12+ 年, 高併發與容量規劃.
> - `2+ 年 Go`: ByteDance (2023/01-2026/08) 以 Kitex/gRPC 建 Go 微服務, 覆蓋這個年資門檻. 履歷沒有寫出 Go 年資數字, 這是舉證形式而非能力缺失.
> - 微服務與高併發 / 高吞吐生產系統: 全域峰值約 5M QPS, 單機房約 2M QPS.
> - 資料結構, 演算法, 設計模式: CS 學位, LeetCode, 履歷有 design pattern.
> - 熟悉 Linux / Unix 與常見中介軟體: Linux, Kafka, RocketMQ, Redis, MySQL, PostgreSQL.
> - 專業英文: TOEIC 830.
> - 加分: `Java`; 2026/06 起有 Agent SDK 與多模型編排 (自我導向, 不是財富場景的生產系統).
>
> `不符合的部分`:
>
> - 職責與加分項都圍繞財富管理, 資產管理或投資產品 (投資組合, 基金, 自動化投顧, NAV, 再平衡). 履歷沒有這條領域, 不把錢包餘額說成 portfolio 或 NAV.
> - 加分項的 `Rust` 履歷未列, 依定稿規則給 `80%`. `Python` 只用於腳本與簡單功能測試, 不算主力語言; 硬性是 Java / Python / Rust 其一, Go 與 Java 已命中.
> - `common middleware internals` 的寫法偏內部原理, 履歷是使用與運維這些中介軟體, 不是實作內部機制.
>
> `投遞前必問`:
>
> - 財富領域是加分還是面試淘汰項, 以及團隊是否接受支付 / 錢包背景轉入.
> - 工作權與出勤 (LinkedIn 寫新加坡, 未寫 onsite 天數). 新加坡 PR 可在地工作.
> - 薪帶未公開, 投遞前要問範圍.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Longbridge Singapore |
| 職稱 (Title) | Senior Backend Engineer (Golang) |
| 部門 (Department) | Wealth Management |
| 角色類型 (Role Type) | `ic` · `internal` · 領域未列入列舉, 標 `null` |
| 地點 (Location) | 新加坡 (LinkedIn 職缺地點) |
| 職缺編號 (Job Post ID) | `4450692961` |
| 原始連結 (Original Link) | [LinkedIn](https://www.linkedin.com/jobs/view/4450692961) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | `5 年`後端, 其中 `2 年` Go |
| 學歷要求 (Min Qualification) | 未載明 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-04) |
| 抓取日期 (Fetched) | 2026-12-04 |
| 建立日期 (Created) | 2026-12-04 |

## 團隊背景 (Team Context)

Longbridge 是面向全球投資人的線上券商, 原文寫 2019 年 3 月成立, 在美國, 新加坡, 香港, 紐西蘭等地持有 22 項金融牌照與資格. 這個角色做財富管理平台的核心後端, 並把共用元件抽到多條財富產品線.

## 崗位職責 (Responsibilities)

- 設計並開發財富管理平台的核心後端, 支援投資組合管理, 資產配置, NAV / 績效計算與再平衡.
- 建置並優化財富管理系統內的共用元件, 提升開發效率與跨產品線複用.
- 找出大規模計算與資料處理流程中的效能瓶頸與可靠性缺口 (例如批次 NAV 計算, 投資組合再平衡), 改善穩定與擴展.
- 確保帳戶, 投資組合與計算模組之間的資料準確與一致, 並持續優化效能.
- 探索把 AI Agent 用在財富管理場景 (例如投顧, 投資組合洞察).

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文 `What We're Looking For`:

- `5+ 年`後端開發經驗, 其中包含 `2+ 年` Go, 並有高效能服務端架構設計經驗.
- 有建置微服務以及高併發 / 高吞吐生產系統的實作經驗.
- 對資料結構, 演算法與設計模式有扎實理解.
- 熟悉 Linux / Unix 環境與常見中介軟體內部機制.
- 具備專業的英文書寫與口說能力.

`加分要求 (Preferred)` — 原文 `Nice to Have`:

- 財富管理, 資產管理或投資產品的領域知識 (例如投資組合管理, 基金產品, 自動化投顧).
- 精通 `Java`, `Python` 或 `Rust`.
- 熟悉 AI 開發, 含 AI Agent 開發及其底層原理.

`其他條件 (Other)`:

- LinkedIn 職缺地點為新加坡, 未另寫工作權或出勤制度.

## 我的對位敘事 (Positioning Angle)

主軸走 `Go 微服務 + 高併發與資料正確性`, 不要假裝懂 NAV 或再平衡. 開場用 ByteDance 的 Go 服務, 分片, 對帳與一致性, 對上高吞吐與資料準確的硬性. Go 年資用 2023-2026 的實際期間說明, 並承認履歷沒有標數字. 財富領域直接承認是新的, 問團隊能接受的學習曲線. AI Agent 只講自我導向的 SDK 工作, 不說成已在投顧場景上線.
