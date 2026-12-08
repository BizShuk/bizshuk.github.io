---
company: "RevenueCat"
title: "Site Reliability Engineer - SWE"
department: "Engineering"
role_type: ic
role_facing: internal
domain: payments
job_post_id: "06c9f91e-095a-461a-9144-8c3f2217edf6"
url: "https://jobs.ashbyhq.com/revenuecat/06c9f91e-095a-461a-9144-8c3f2217edf6/"
source: ashby
posted: null
expiry: null
fetched: 2026-12-04
created: 2026-12-04
min_years: 5
education: null
score: 74
status: not_applied
status_updated: 2026-12-04
---
# RevenueCat - Site Reliability Engineer - SWE

[← 回到 RevenueCat 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-04, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `74 / 100`
>
> `結論`: 遠端 Senior SRE, 但職缺明文要的是有穩固軟體工程背景的人, 去設計, 建置並支撐可靠的核心系統, 不是擁有叢集的基礎設施 SRE. 硬性 (`About you`) 的 `5+ 年`大型系統, 故障模式與指標, 生產除錯, 以及可被採用的框架 / 服務, 履歷都對得上: 約 5M QPS, 99.99% SLO, on-call, 以及 AWS Lambda framework, EventBus, Secret Manager plugin. 官方 Ashby 職缺仍開放, 地點是 Remote, 主列 EMEA, 次列 Americas (EST only) 與 `APAC`; 新加坡落在 APAC, 沒有另加時區限制. 真正的缺口在加分項: 明文要 Python 的效能特性 (`Profiling`, `GIL`, `Pyo3`), 履歷的 Python 只用於腳本與簡單功能測試, 這條面試會被追問, 不能擴大陳述. 資料庫則是使用, 分片與 SQL 調優, 不是引擎內部, 也沒有 `ScyllaDB`. 分數落在 `65-79`, 與同庫 [Workato Senior Software Engineer (Golang - Platform)](../workato/senior_software_engineer.golang_platform.md) (`72`) 對齊, 高於同庫 [ByteDance Backend Software Engineer (SRE) - Cloud Infrastructure](../bytedance/backend_software_engineer.sre_cloud_infrastructure.md) (`70`), 因為本檔要的是業務核心系統的 SWE 可靠性, 不是儲存 / 計算 / DB 平台.
>
> `符合的部分`:
>
> - `5+ 年`設計並維護複雜, 大型, 持續成長的系統: 12+ 年, 錢包微服務, 約 5M QPS, 跨機房, 2x 壓測, 99.99% SLO.
> - 在完全遠端文化裡協作與溝通: 職缺對 APAC 遠端開放; 履歷有跨團隊協作與 on-call.
> - 審設計與程式時會想到故障模式, 瓶頸, 遷移, 發布與指標: 履歷有 SLO, 容量規劃, 可觀測性與事故處理.
> - 生產問題的除錯與根因: 履歷有 on-call 與事故處理.
> - 建置讓系統預設就可靠, 快速, 可擴展, 且會被別人採用的框架, 函式庫, 服務與自動化: 履歷有共享的 AWS Lambda framework, EventBus 與 Spring Secret Manager plugin.
> - 加分: 高可用, 高吞吐 API (HTTP / `gRPC`); 快取與分片 (`Redis`, 分片與讀寫分離); AWS, `Prometheus`, `Grafana`; 分散式追蹤有 Jaeger, 與 `OpenTelemetry` 相鄰.
> - 會使用 AI 工具: 2026/06 起有自我導向的 Agent SDK 與工具使用, 不是生產 SRE 工作流的交付.
>
> `不符合的部分`:
>
> - 加分項要求 `Solid knowledge of Python`, 含撰寫與效能特性, 以及 `Profiling`, `GIL`, `Pyo3` extensions. 履歷把 Python 寫成腳本與簡單功能測試, 另有 LeetCode. 這不是生產級 Python, 更沒有解釋器或擴充效能的證據. 若日常與面試以 Python 為主, 這是真實缺口, 不要用腳本經驗頂. 評分上, 通用 Python 算命中, `Profiling` / `GIL` / `Pyo3` 屬優化 Python 的部分扣分 (`50%`), 且只是加分項.
> - 加分項要求對資料庫內部與效能有深入理解 (`PostgreSQL`, `MariaDB` / MySQL, `ScyllaDB`). 履歷有 MySQL, PostgreSQL, 分片, 讀寫分離與 SQL / 索引調優, 是使用層, 不是引擎內部, 也沒有 ScyllaDB.
> - 職缺會接觸基礎設施管理, 多區高可靠服務, 以及 disaster planning. 履歷的 `Kubernetes` 與 `Terraform` 只到部署, 不可主張叢集或平台所有權. 這不是硬性條目, 但 6 個月職責會碰到, 要自己說清楚界線.
> - `Honeycomb` 沒有對應事實. 觀測堆疊裡已有 Prometheus, Grafana 與 Jaeger, 可當相鄰工具, 不要說用過 Honeycomb.
>
> `投遞前必問`:
>
> - APAC 遠端從新加坡應徵, 是否還有未寫在職缺上的重疊工時要求. 美洲寫了 EST only, APAC 沒有另標時區.
> - 日常語言是不是 Python, 以及 `GIL` / `Pyo3` / profiling 會不會進面試. 不承認就不要假設過篩率.
> - 薪酬 `$230K` 是否為美元年薪, APAC 是否同一級距, 以及股權與 10 年行權窗對新加坡居民的安排.
> - on-call 頻率, 以及這個位子親手寫核心服務與擁有基礎設施的比例.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | RevenueCat |
| 職稱 (Title) | Site Reliability Engineer - SWE |
| 部門 (Department) | Engineering |
| 角色類型 (Role Type) | `ic` · `internal` · `payments` |
| 地點 (Location) | Remote. 官方 Ashby 主列 EMEA, 次列 Americas (EST only) 與 APAC. 新加坡屬 APAC, 職缺未另限時區 |
| 遠端資格 (Remote eligibility) | 開放 APAC (含新加坡). Americas 限 EST; 本檔不以美洲時區應徵 |
| 職缺編號 (Job Post ID) | Ashby `06c9f91e-095a-461a-9144-8c3f2217edf6` |
| 原始連結 (Original Link) | [Ashby 官方職缺](https://jobs.ashbyhq.com/revenuecat/06c9f91e-095a-461a-9144-8c3f2217edf6/) (申請頁 [application](https://jobs.ashbyhq.com/revenuecat/06c9f91e-095a-461a-9144-8c3f2217edf6/application)). 發現來源 [Dynamite Jobs](https://dynamitejobs.com/company/revenuecat/remote-job/site-reliability-engineer-swe) |
| 薪酬 (Package) | `$230K` (Ashby `compensationTierSummary`: `$230K • Offers Equity`). 幣別職缺未明寫, 以美元年薪理解, 投遞前需確認 |
| 最低年資 (Min Experience) | `5` 年 |
| 學歷要求 (Min Qualification) | 原文未列 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-04) |
| 抓取日期 (Fetched) | 2026-12-04 |
| 建立日期 (Created) | 2026-12-04 |

## 團隊背景 (Team Context)

RevenueCat 為 App 業務提供訂閱與變現的基礎設施與工具. 原文寫已覆蓋半數以上新上架的訂閱 App, 年處理 `$18B+` 的購買量, 客戶從獨立開發者到 OpenAI 的行動團隊. 遠端優先, 180+ 人分布在 30+ 個國家. 這個位子是 Engineering 團隊的 Senior SRE, 但要的是有穩固 SWE 背景的人, 去設計並支撐核心系統的可靠性, 可擴展性, 效率與可見度; 系統觸及數億終端使用者, 並管理數十億美元級的交易.

## 崗位職責 (Responsibilities)

原文以到職後的時間窗描述職責, 沒有另列日常條目.

`第一個月`:

- 與團隊和 mentor 密集會面, 熟悉狀況.
- 熟悉基礎設施: 程式庫, 服務, 可觀測性堆疊, 雲供應商, 基礎設施管理與整體架構.
- 熟悉工作流與訂閱業務概念.
- 實作並交付第一個專案.

`前 3 個月`:

- 能自行界定範圍並獨立完成任務.
- 開始 on-call 訓練.
- 參與 code review, 並以測試, 可見度等方式改善服務可靠性與品質.

`前 6 個月`:

- 參與風險評估, 災難規劃與回應策略.
- 關注 uptime, 找出觀測盲點並補上可觀測性.
- 與產品工程師合作, 設計新功能的可靠發布.
- 從框架或營運角度, 參與建置多區, 高可靠服務.
- 審查程式與提案, 並參與架構討論.

`前 12 個月`:

- 熟悉系統主要元件, 能除錯複雜問題.
- 提出改善服務與基礎設施的自主倡議.
- 能規格化並架構中大型專案, 收集回饋, 並設計驗證與發布計畫.
- 指導其他工程師.
- 影響組織, 提升整體可靠性, 可擴展性與效能.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文 `About you`:

- 具備 `5+ 年`設計並維護複雜, 大型, 持續成長之系統的經驗.
- 能與他人協作, 並能在完全遠端的文化裡有效溝通.
- 審查新系統設計或程式時, 會自然想到可能出錯的地方: 邊界情況, 故障模式, 瓶頸, 遷移, 發布, 有意義的指標等. 會確保有足夠指標來判斷系統是否正常.
- 喜歡除錯並找出生產問題的根因.
- 喜歡建置讓系統預設就可靠, 快速, 可擴展的框架, 函式庫, 服務與自動化, 而且會被別人採用.
- 看到損壞的東西會主動修復或提出改善.
- 行動快, 能快速測試與迭代.
- 會經常使用 AI 工具來輔助編碼, 調查與分析, 但仍然重視工藝, 品質與設計.

`加分要求 (Preferred)` — 原文 `Preferred Experience`:

- 有支援高可用, 高吞吐 REST API 的經驗.
- 有快取與分片的經驗.
- 對 Python 的撰寫與效能特性有紮實理解, 含 `Profiling`, `GIL`, `Pyo3` extensions.
- 有 AWS 雲, 以及 `Prometheus`, `OpenTelemetry`, `Grafana`, `Honeycomb` 等可觀測性堆疊的經驗.
- 對資料庫內部與效能有深入理解: `PostgreSQL`, `MariaDB` / MySQL, `ScyllaDB`.

`其他條件 (Other)`:

- 全職, 完全遠端. 官方地點: EMEA, Americas (EST only), APAC. 薪酬級距 `$230K`, 另提供股權, 既得選擇權有 10 年行權窗, 每年 4-5 週彈性休假, 以及共用工作空間與學習津貼. 2026-12-04 在 Ashby 職缺板上仍為開放職缺.

## 我的對位敘事 (Positioning Angle)

主軸走 `高吞吐後端 SWE + SLO / on-call + 被採用過的內部框架`, 不要自稱 SRE 平台工程師, 也不要把 Python 腳本說成生產語言. 開場用 ByteDance 錢包服務的規模, 99.99% SLO, 容量規劃與事故處理, 對上 `5+ 年`大型系統與可靠性硬性. 再用 AWS Lambda framework, EventBus 與 Secret Manager plugin, 回應「建出別人願意用的框架」. 快取, 分片, AWS, Prometheus 與 Grafana 用履歷已有的事實帶過. Python 要在第一輪自己講清楚: 只用在腳本, 簡單測試與 LeetCode, 沒有 `GIL` / `Pyo3` / 生產 profiling 的證據; 若團隊以 Python 為主, 先問清再決定是否投入面試準備. `Kubernetes` 與 `Terraform` 只講部署層. 訂閱變現與錢包 / 支付資料相鄰, 但不要把 IAP 或 RevenueCat 的業務說成已經做過.
