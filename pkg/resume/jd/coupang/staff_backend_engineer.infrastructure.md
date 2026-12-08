---
company: "Coupang"
title: "Staff Backend Engineer(Infrastructure)"
department: "zz-Evergreen Requisition"
role_type: staff_ic
role_facing: internal
domain: cloud_platform
job_post_id: "8047677"
url: "https://www.coupang.jobs/en/jobs/?gh_jid=8047677"
source: greenhouse
posted: 2026-07-06
expiry: null
fetched: 2026-11-27
created: 2026-11-27
min_years: 8
education: bachelor_stem
score: 79
status: not_applied
status_updated: 2026-11-27
---
# Coupang - Staff Backend Engineer(Infrastructure)

[← 回到 Coupang 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-11-27, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `79 / 100`
>
> `結論`: 值得投. 基本資格是 8 年後端, Java 與 Spring, AWS, 以及高可用分散式系統, 履歷都有對應事實. 這個位子要從零做耐久執行的工作流平台, 加分項裡的 `Temporal` 或 `Cadence`, `5-6 個 9`, Cassandra, TiDB 都沒有, Python 專家級優化只給 `50%` 覆蓋. 分數是覆蓋率, 不是錄取機率.
>
> `符合的部分`:
>
> - `學士`: Computer Science 學士與碩士, 涵蓋正文的 CS, 電機, 數學或相近科系.
> - `8 年+` 後端: 12+ 年.
> - `Java` 與 `Spring`: Java 4.5 年, Spring Boot, Batch, Data, MVC.
> - `AWS`: Change Healthcare 的 Lambda, S3, CloudFront, CloudWatch, SNS, Apigee. AWS Solutions Architect Associate, 2018/08.
> - `高可用分散式系統`: 微服務, HA, 跨機房通道, 交易資料冗餘.
> - `Kubernetes` 與容器 (加分): TSMC 與 Droi 的 Kubernetes, Docker, Istio, Argo CD.
> - `可觀測性` 的一部分 (加分): EFK, Prometheus, Grafana. 沒有點名分散式追蹤產品.
> - `AI 用於系統` 的弱相鄰 (加分): TSMC 的 GPU 推論排程是資源飽和, 不是工作流平台的預測擴展或自癒. 個人 Agent SDK 也不是這個平台.
> - 新加坡公民或 PR: 履歷是 PR.
> - `12+ 年` (加分的年資): 達標. `支援全球流量的後端基礎設施` 只部分達標, 見不符合.
>
> `不符合的部分`:
>
> - `Temporal` 或 `Cadence` 程式模型與底層架構: 沒有. 履歷有 EventBus, NATS, 跨機房傳輸, 不是耐久工作流引擎.
> - `5-6 個 9` 的維運紀錄: 沒有可用性數字.
> - 從零做過資料庫, 訊息佇列或編排引擎: 沒有這種等級的作品. EventBus 是共用框架, 不是這類引擎.
> - `Java` 與 `Python` 都要專家級, 含並行與記憶體: Java 有年資, 沒有 JVM 記憶體專長的寫法. Python 通用算命中, 但含並行與記憶體的專家級屬優化用法, 依定稿規則只給 `50%`.
> - `Cassandra`, `TiDB`: 沒有. 有的是 RDB, Elasticsearch, MongoDB, Redis.
> - 職責裡的分散式鎖, timer, 決定性執行: 沒有對應專案.
> - Greenhouse 部門名仍是 `zz-Evergreen Requisition`. 正文說是 Application Infrastructure 的 greenfield 團隊.
>
> `投遞前必問`:
>
> - 團隊是要相容 Temporal 或 Cadence, 還是自建一套新模型.
> - `5-6 個 9` 是設計目標還是入職前必須已達成的紀錄.
> - Staff 與 Senior 如何分, 正文同時寫 Senior/Staff.
> - 與另一檔 Staff Backend 是否同一招募流程.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Coupang |
| 職稱 (Title) | Staff Backend Engineer(Infrastructure) |
| 部門 (Department) | zz-Evergreen Requisition |
| 角色類型 (Role Type) | `staff_ic` · `internal` · `cloud_platform` |
| 地點 (Location) | 新加坡. 只開放給新加坡公民與 PR |
| 職缺編號 (Job Post ID) | `8047677` (requisition `8910`) |
| 原始連結 (Original Link) | <https://www.coupang.jobs/en/jobs/?gh_jid=8047677> |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | `8 年` 後端. 加分寫 `12+ 年` |
| 學歷要求 (Min Qualification) | Computer Science, Electrical Engineering, Math 或相近學士 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-11-27) |
| 抓取日期 (Fetched) | 2026-11-27 |
| 建立日期 (Created) | 2026-11-27 |

## 團隊背景 (Team Context)

Application Infrastructure 裡的 greenfield 團隊, 要做一組系統, 讓數百個領域團隊能快速開發工作流, 支撐像 rocket delivery 這類關鍵基礎設施. 正文說有數億美元營收流過這些系統, 並要從零設計可靠的工作流服務.

他們要找 Senior/Staff, 領導下一代耐久執行平台的架構與實作. 工程師要用程式寫長時間, 可靠的工作流. 目標寫著 `5-6 個 9`, 並用 AI 做自動化與自癒.

`first_published` 2026-07-06. `updated_at` 2026-10-02. 辦公室 Singapore. Greenhouse 部門名是 `zz-Evergreen Requisition`.

## 崗位職責 (Responsibilities)

- 為 `5-6 個 9` 設計. 處理分散式狀態的尾延遲與邊界情況.
- 整合 AI/ML 做系統自動化, 包含預測擴展, 自動瓶頸偵測與智慧錯誤恢復.
- 處理分散式鎖, timer 與決定性執行, 並用資料驗證架構.
- 與產品團隊跨職能合作, 提供符合業務需要的基礎設施.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文 `Basic Qualifications`:

- Computer Science, Electrical Engineering, Math 或相近學士.
- `8 年+` 後端軟體開發.
- 熟練 Java 與 Spring Framework.
- 有雲環境經驗, 特別是 AWS.
- 有建設並維護高可用分散式系統的經驗.

`加分要求 (Preferred)` — 原文 `Preferred Qualifications`:

- `12+ 年`, 且做過支撐全球流量的後端基礎設施.
- 有維運 `5-6 個 9` 系統的紀錄.
- 從零設計並部署關鍵系統, 例如資料庫, 訊息佇列或編排引擎.
- Java 與 Python 專家級, 理解並行與記憶體管理.
- 有用 AI/ML 自動化系統功能與維運的經驗或架構願景.
- 熟悉 Temporal 或 Cadence 的程式模型與底層. 有 Kubernetes 與容器.
- Cassandra 與 TiDB.
- 用分散式追蹤與遙測做可觀測性.

`其他條件 (Other)`:

- 只收新加坡公民與永久居民.
- 額滿可提前關閉. 資料不實可撤銷 offer. 職稱可依經歷調整.
- 流程: Application Review, Job Fit Interview, Focus Interview, Offer.
- 隱私說明: <https://privacy.coupang.com/en/land/jobs/>
- 薪酬未在正文出現.

## 角色評估 (Role Assessment)

`評估日期`: 2026-11-27

| 面向 | 判斷 | 依據 |
| --- | --- | --- |
| 真實職級 | Senior 到 Staff 的動手架構職, 不是經理 | `原文` Senior/Staff Engineer, architectural design and implementation |
| 影響範圍 (Scope) | 給數百個領域團隊用的工作流平台, 正文宣稱流過數億美元營收 | `原文` hundreds of domain teams, hundreds of millions of dollars of revenue |
| 組織位置 | 內部平台, greenfield, 服務營收流程 | `原文` Application Infrastructure, greenfield, rocket delivery |
| 業務壓力 | 讓領域團隊快速做出可靠的長時工作流 | `原文` rapid workflow development, durable execution |
| 成長天花板 | Staff 平台職. 正文沒有 Principal 或經理路徑 | `推論` |
| 風險與紅旗 | Evergreen 部門名對上 greenfield 宣言, 團隊是否已成立不清楚. `5-6 個 9` 與 AI 自癒寫得很滿, 像目標清單 | `原文` 部門名與職責用詞 |

`角色本質`: `從零做耐久工作流平台的 Staff 後端, Java 與 AWS 是入場券, Temporal 類系統才是工作本體.`

## 機會 (Opportunities)

- `能力資產`: 做完會有工作流引擎或耐久執行平台的生產所有權, 補上履歷有傳輸與框架, 沒有編排引擎的空缺.
- `軌道轉換`: 仍在內部平台, 只是從資料與 Kubernetes 往工作流引擎靠. 不是新職涯類型.
- `市場訊號`: 庫內平台職缺多, Kubernetes 與穩定性架構已有. 耐久執行這一支目前沒有第二檔, 所以它是專長而不是已形成的軌道.
- `槓桿與網絡`: Coupang 的流量與交付場景是平台作品的規模背書. 部門名若仍是 evergreen, 這個槓桿要等團隊確認.

## 路線圖 (Roadmap)

`投遞前 (0-2 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 履歷突出 Java, Spring, AWS, 跨機房與 Kubernetes, 不寫 Temporal | 3 天 | 技能用詞與事實一致 |
| 讀 Temporal 或 Cadence 的公開程式模型, 筆記標成閱讀 | 1 週 | 能解釋 workflow, activity, timer, 不聲稱用過 |
| 問 greenfield 團隊是否已有人, 以及要相容哪一個模型 | 2 週 | 有答案再準備系統設計 |

`面試 (2-6 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 用跨機房傳輸講一致性, 重試與失敗, 對位耐久執行 | 第 3 週 | 一題設計, 明確說這不是 Temporal |
| Java 與 Spring 準備一個生產服務的結構與測試 | 第 3 週 | 能講模組邊界 |
| 反問可用性目標的現況與資料庫選型 | 第 4 週 | 問題清單 |

`到職 90 天`:

| 階段 | 可交付成果 | 對準的業務壓力 |
| --- | --- | --- |
| 30 天 | 寫下一個工作流的失敗模型: 鎖, timer, 重試 | 長時流程可靠 |
| 60 天 | 做出一條最小工作流的可觀測路徑 | 讓領域團隊敢用 |
| 90 天 | 讓一個領域團隊用這條路徑跑一個真實流程 | 快速開發工作流 |

`1-3 年`:

```mermaid
flowchart LR
    A["現在: Java 與平台 Tech Lead"] -->|"投遞"| B["Coupang 工作流 Staff"]
    B -->|"補上引擎所有權"| C["工作流或平台 Staff"]
    B -->|"若團隊未成立"| D["鄰近的基礎設施職"]
```

到達下一步所需的證據:

- 一個被領域團隊使用的工作流運行時, 有失敗與重試的營運數據.
- 架構決定紀錄, 包含為何不是, 或為何是, Temporal 或 Cadence.

## 我的對位敘事 (Positioning Angle)

順序是 Java 與 Spring, AWS, 然後是跨機房可靠性與 Kubernetes. 主動說沒有 Temporal, Cadence, Cassandra, TiDB, 也沒有 5 個 9 的數字. EventBus 與 NATS 只說明做過訊息與框架, 不說成工作流引擎. Python 被問到就說不是主語言.
