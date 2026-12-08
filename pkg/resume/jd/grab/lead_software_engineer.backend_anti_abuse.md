---
company: "Grab"
title: "Lead Software Engineer, Backend"
department: "Anti Abuse"
role_type: lead
role_facing: internal
domain: security
job_post_id: "MCF-2026-2095309"
url: "https://www.mycareersfuture.gov.sg/job/engineering/lead-software-engineer-backend-grabtaxi-holdings-07bd033f10965f9b9a4308dfa4d87de0"
source: mycareersfuture
posted: 2026-11-23
expiry: 2026-12-23
fetched: 2026-11-27
created: 2026-11-27
min_years: 6
education: null
score: 76
status: not_applied
status_updated: 2026-11-27
---
# Grab - Lead Software Engineer, Backend (Anti Abuse)

[← 回到 Grab 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-11-27, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `76 / 100`
>
> `結論`: 這是 Grab `Anti Abuse` 的後端 Lead, 負責把濫用風險做成可營運的服務, 不是既有 FLIP 那份內部框架職. 硬性條目 (上線後端, 至少一種後端語言與 API, 分散式系統與可靠性, 跨團隊技術領導) 履歷都有對應, 扣分來自職缺本質是 trust and safety, 而履歷沒有 fraud, anti-abuse 或 identity 產品. 值得投, 不當成與 FLIP 同一檔.
>
> `符合的部分`:
>
> - `designing, building, and operating production backend systems`: ByteDance 錢包資料平台與 Change Healthcare 的後端服務都是上線系統, 不是原型.
> - `at least one backend programming language` 與 `designing APIs`: Java / Spring 4.5 年, 另有 Golang 與 JavaScript; Change Healthcare 做過 API 與 Apigee 遷移.
> - `distributed systems, databases, testing, and production reliability`: 跨機房資料通道, RDB / Redis / MongoDB / Elasticsearch, 單元與整合測試, 覆蓋率目標 90% 以上.
> - `leading technical design and delivery, and influencing decisions across teams`: ByteDance Tech Lead, 協調多團隊才落地新機房; Change Healthcare 管 5 人並做過 30+ 輪面試.
> - `cloud infrastructure, monitoring, and large-scale consumer products` (加分): AWS, Kubernetes, EFK / Grafana; ByteDance 是區域級消費者產品. 監控棧不是 Datadog, 概念可對位.
> - `event-driven systems` (加分, 部分): EventBus 與 event annotation 是事件驅動, 不是規則引擎或串流決策.
> - 新加坡 PR, 職缺在新加坡.
>
> `不符合的部分`:
>
> - `trust and safety, fraud prevention, anti-abuse, identity, or security engineering`: 履歷的安全是 JWT, KMS, Fortify 這類應用安全, 沒有濫用偵測, 身分或詐欺產品. 這會被當成領域題, 不是工具題.
> - `low-latency systems and data flows that support risk decisions`: 履歷有跨機房一致性, 沒有為風險裁決做過低延遲資料流.
> - `rules engines, or machine-learning-backed decisions`: 沒有規則引擎, 也沒有把模型接到執法動作的經驗. 個人 Agent SDK 不是這條決策鏈.
> - `data-informed trade-offs` 的舉證: 有過取捨 (冗餘設計讓維護成本下降), 但沒有決策成效或使用者影響這類結果指標.
> - Go 未標年資. 本檔硬性要求沒有點名 Go, 若面試改考實作語言, 可證明深度仍弱.
>
> `投遞前必問`:
>
> - Lead 有沒有 direct report, 還是只 mentor. 原文只寫 mentor 與技術方向.
> - 風險決策是規則為主, 還是已接上模型. 這決定領域缺口會不會在第一輪就被卡.
> - ByteDance 與 Grab 都做東南亞消費者服務, 確認有沒有競業或資料敏感審查. 這是推論, 不是原文限制.
> - 月薪 `SGD 10000-15000` 是 base 還是已含變動薪酬.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Grab (刊登主體 GRABTAXI HOLDINGS PTE. LTD.) |
| 職稱 (Title) | Lead Software Engineer, Backend |
| 部門 (Department) | Anti Abuse |
| 角色類型 (Role Type) | `lead` · `internal` · `security` |
| 地點 (Location) | 新加坡, 3 Media Close, 138498 (D05). Permanent, Full Time. MCF 職級 `Senior Executive`. 職缺數 1 |
| 職缺編號 (Job Post ID) | `MCF-2026-2095309` |
| 原始連結 (Original Link) | https://www.mycareersfuture.gov.sg/job/engineering/lead-software-engineer-backend-grabtaxi-holdings-07bd033f10965f9b9a4308dfa4d87de0 |
| 薪酬 (Package) | `SGD 10000-15000 / 月` |
| 最低年資 (Min Experience) | `6 年` (MCF `minimumYearsExperience`; 本文 Qualifications 未再寫年資) |
| 學歷要求 (Min Qualification) | 未載明 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-11-27) |
| 抓取日期 (Fetched) | 2026-11-27 |
| 建立日期 (Created) | 2026-11-27 |

## 團隊背景 (Team Context)

`Anti Abuse engineering team` 做的系統用來保護 Grab 的使用者, 合作夥伴與服務, 不被濫用. 團隊要跨 product 與 engineering 辨識風險, 並交出可運作的防護. 角色要把持續變化的風險做成可擴充的後端, 在防護與合法使用者體驗之間取捨.

## 崗位職責 (Responsibilities)

原文 `The Critical Tasks You Will Perform`:

- 領導 abuse prevention 與 risk controls 的後端服務與 API 的架構, 開發與營運.
- 把新的濫用模式與產品需求轉成可維護, 可擴充的技術方案.
- 建立可靠, 低延遲的系統與資料流, 支撐風險決策與執法動作.
- 與 product, mobile, data science, security, operations 一起交付端到端防護.
- 訂技術方向, review 設計與程式, 引導工程取捨.
- 定義並監控服務與結果指標, 包含可靠性, 決策成效與使用者影響.
- 加強可觀測性, 測試, 韌性與 incident response.
- Mentor 工程師, 維持協作的工程文化.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` - 原文 `Required Qualifications`:

- 有設計, 建造並營運上線後端系統的經驗.
- 至少一種後端語言夠熟, 且有設計 API 的經驗.
- 對分散式系統, 資料庫, 測試與上線可靠性有扎實理解.
- 領導過技術設計與交付, 並能跨團隊影響決策.
- 能處理技術問題, 並做出清楚, 有資料依據的取捨.
- 書面與口語溝通清楚.

`加分要求 (Preferred)` - 原文 `Good to have`:

- trust and safety, fraud prevention, anti-abuse, identity 或 security engineering.
- event-driven systems, streaming data, rules engines, 或由 machine learning 支撐的決策.
- 熟悉雲端基礎設施, 監控, 以及大規模消費者產品.

`其他條件 (Other)`:

- 地點新加坡, Permanent 與 Full Time, 職缺數 1.
- 福利原文含定期壽險與醫療險, GrabFlex, 育嬰與生日假, Love-all-Serve-all 志工假, Grabber Assistance Programme, FlexWork (含差異化工時).
- Equal opportunity: 國籍, 族群, 宗教, 年齡, 性別認同, 性傾向, 家庭責任, 身心障礙及其他個人特質不作為差別對待.
- 本文沒有把 Go, Datadog 或 AWS 寫進 Qualifications. 那些只出現在 MCF 技能標籤, 不當成原文要求.

## 角色評估 (Role Assessment)

`評估日期`: 2026-11-27

| 面向 | 判斷 | 依據 |
| --- | --- | --- |
| 真實職級 | 標題是 Lead, 職責是架構, 交付, mentor, 沒有寫 direct report. 對齊資深 IC / tech lead, 不是 people manager | `原文` 標題與 mentor 字句; `推論` 未寫帶人編制 |
| 影響範圍 (Scope) | Grab 產品面上的濫用防護, 跨 product, mobile, data science, security, operations. 不是單一內部函式庫 | `原文` |
| 組織位置 | 防護系統, 服務於既有超級應用的使用者與夥伴. 不是新創產品, 也不是對外銷售 | `原文` 團隊簡介; `推論` 成本屬風險控制而非新營收線 |
| 業務壓力 | 濫用手法會變, 系統要同時擋攻擊又不能誤傷正常使用者 | `原文` evolving risks, legitimate users |
| 成長天花板 | 往 trust and safety 的 staff 或安全平台走有題材; 這個編制看不出 Director 軌道 | `推論` 職缺沒寫上一級 |
| 風險與紅旗 | 月薪上限 `SGD 15000` 對 Lead 可能偏低, 但是否只是申報區間未知. 領域篩選可能早於系統設計面試 | `原文` 薪幅; `推論` 市場錨點 |

`角色本質`: 區域級產品的反濫用後端 Lead, 真實工作是風險系統的技術負責人, 不是人資經理.

## 機會 (Opportunities)

- `能力資產`: 做完會多出可寫進履歷的 trust and safety 系統: 風險決策資料流, 結果指標, 以及防護與誤殺之間的取捨. 這是現在履歷沒有的產品領域.
- `軌道轉換`: 從資料平台 / 一般後端轉到安全與反濫用. 不是客戶面向, 也不是交易室.
- `市場訊號`: 庫內 Grab 另有 FLIP 後端 Lead (`80`, 內部平台). 本檔是同一職稱, 不同團隊, 市場上反濫用與 fraud 工程職持續單獨掛出.
- `槓桿與網絡`: Grab 品牌, 以及和 data science, security, operations 的固定協作. 接觸面是產品與風險, 不是企業客戶.

## 路線圖 (Roadmap)

`投遞前 (0-2 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 用一頁寫清錢包跨機房一致性與 Change Healthcare 應用安全, 各自不是 fraud 系統 | 3 天 | 能在 5 分鐘內主動劃清領域邊界 |
| 補一個風險決策的讀圖: 事件進來, 規則或特徵, 動作, 誤殺怎麼量 | 1 週 | 白板能畫出延遲, 一致性與人工覆核的取捨 |
| 問內推或招募: 編制, 模型是否已上線, 競業審查, 薪幅口徑 | 投遞前 | 四個問題有書面答案再送 |

`面試 (2-6 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 準備兩則故事: 跨團隊落地資料遷移, 以及安全修補 (JWT / KMS / Fortify) | 面試前 | 每則有約束, 取捨與結果數字 |
| 準備 API 與可靠性設計題, 語言用 Java, 不主動把深度押在 Go | 面試前 | 能講 timeout, retry, idempotency, 觀測 |
| 反問決策成效指標與 on-call 誰扛 | 每輪結尾 | 知道這個 Lead 是設計為主還是值班為主 |

`到職 90 天`:

| 階段 | 可交付成果 | 對準的業務壓力 |
| --- | --- | --- |
| 30 天 | 畫出現有濫用防控路徑與資料流, 標出沒有指標的決策點 | 風險在變, 但成效要量得到 |
| 60 天 | 為一條執法或攔截路徑補上可靠性與誤殺指標 | 防護不能打壞正常使用者 |
| 90 天 | 交一個可復用的偵測或處置改動, 並寫清 rollback | 把一次性規則收成可維護服務 |

`1-3 年`:

```mermaid
flowchart LR
    A["現在: 資料平台 Tech Lead"] -->|"補反濫用領域"| B["Anti Abuse Lead"]
    B -->|"決策系統可舉證"| C["Trust and Safety Staff"]
    B -->|"平台化規則與資料流"| D["安全平台 Lead"]
```

到達下一步所需的證據:

- 至少一條上線的風險決策路徑, 含延遲, 命中與誤殺.
- 跨 product 與 security 推過一次技術取捨, 而且被採用.
- 若走 Staff, 要有別的隊伍復用你的偵測或資料合約, 而不只是單服務功能.

## 我的對位敘事 (Positioning Angle)

先講 ByteDance 把一次性遷移收成跨業務採用的資料平台, 以及跨團隊技術決策. 再講 Change Healthcare 的應用安全與 API, 主動說明那不是 fraud 或 anti-abuse. 最後才講個人 Agent SDK, 並限定它只證明你會把模型放進工作流, 不證明你做過風險執法. 被問 Go 時直接說年資未在履歷量化, 實作深度用 Java 與分散式設計承接. 不要把這檔說成 FLIP 框架職.
