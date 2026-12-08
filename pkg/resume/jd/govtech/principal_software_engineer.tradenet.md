---
company: "GovTech"
title: "Principal Software Engineer - TradeNet"
department: "TradeNet"
role_type: architect
role_facing: internal
domain: null
job_post_id: "MCF-2026-2105985"
url: "https://www.mycareersfuture.gov.sg/job/information-technology/principal-software-engineer-tradenet-government-technology-agency-99581969c7978d6614930c66b7923729"
source: mycareersfuture
posted: 2026-11-24
expiry: 2026-12-24
fetched: 2026-11-27
created: 2026-11-27
min_years: 8
education: null
score: 55
status: not_applied
status_updated: 2026-11-27
---
# GovTech - Principal Software Engineer (TradeNet)

[← 回到 GovTech 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-11-27, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `55 / 100`
>
> `結論`: TradeNet 重建的技術負責人, 原文把這個位子寫成 Chief Architect: 技術權威, 不帶人, 但要跨 5 個以上團隊, 40 名以上工程師訂架構. 雲原生, Java, 資料合規與個人規模的 AI 有部分覆蓋. Principal 相對現職 Tech Lead 是跨兩級, 加上沒有這個規模的架構任期, 分數落在 50-64. 不列主投, 只在想累積政府關鍵系統架構時當拉伸.
>
> `符合的部分`:
>
> - `At least 12 years of hands-on software engineering`: 12+ 年, 而且不是純管理, ByteDance 與之前都有實作.
> - `cloud-native`, `event-driven`, `API-first`, `infrastructure-as-code`, 最好 AWS: Kubernetes, Terraform, Argo CD, AWS, 事件驅動與 API. 沒有在 AWS 上重建國家系統的規模.
> - `Java/JVM`, `PostgreSQL`, cloud-native tooling: Java 4.5 年, Droi 有 PostgreSQL. Kotlin 原文說不是重點.
> - `AI/LLM-assisted engineering` 超過自動完成 (部分): 個人 Agent SDK 與多模型編排. 沒有用 AI 做遺留系統逆向的專案.
> - `data residency, retention, compliance` (加分): ByteDance 把資料落地, 保留與合規一致性做成生命週期. 這是少數直接相鄰的條目.
> - `prior engineering management` (加分): Change Healthcare 管 5 人. 原文說管理經驗有用, 但本職是 IC.
> - `fault isolation` 與不能停機 (部分): 有 HA 與跨機房冗餘, 沒有 blast-radius 這套架構作品.
>
> `不符合的部分`:
>
> - `significant time spent as a principal/staff engineer or architect`: 職稱是 Senior / Tech Lead, 沒有 Principal, Staff 或 Architect 的任期.
> - `overall technical lead across multiple teams (5+ teams, 40+ engineers)`: 沒有這個幅度. Change Healthcare 是 5 人. ByteDance 是跨團隊協調資料遷移, 不是 40 人程式的總架構師.
> - `legacy modernisation`: 拆 monolith, 離開 on-prem, 從不完整程式重建業務邏輯. 履歷的遷移是機房, 雲與企業方案, 不是 Java/J2EE monolith 的 strangler.
> - `architecture documents and RFCs` 要能獨立被團隊實作: 履歷沒有這類文件作品.
> - `Singapore government technology ecosystem` 與 trade, customs: 沒有 GovTech, SGTS, IM8/CSA, 也沒有貿易或海關.
> - `Java/J2EE legacy`: Java 有, J2EE 未寫.
> - MCF 最低年資是 8, 本文硬性寫至少 12 年. 年資達標, 但不能抵銷職級幅度.
>
> `投遞前必問`:
>
> - 沒有 Principal 任期, 也沒有 40 人跨團隊架構的人, 履歷關過不過.
> - Chief Architect 是這張職缺的職稱, 還是另有一位, 這個 Principal 是其中一員.
> - 重建時程與遺留程式的可讀程度.
> - 薪幅 `SGD 18000-26000` 對沒有政府體系經驗的人實際落點.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | GovTech (刊登主體 GOVERNMENT TECHNOLOGY AGENCY) |
| 職稱 (Title) | Principal Software Engineer - TradeNet |
| 部門 (Department) | TradeNet |
| 角色類型 (Role Type) | `architect` · `internal` · `null` |
| 地點 (Location) | 新加坡, 10 Pasir Panjang Road, Mapletree Business City, 117438 (D05). Permanent, Full Time. MCF 職級 `Senior Management`. 職缺數 1 |
| 職缺編號 (Job Post ID) | `MCF-2026-2105985` |
| 原始連結 (Original Link) | https://www.mycareersfuture.gov.sg/job/information-technology/principal-software-engineer-tradenet-government-technology-agency-99581969c7978d6614930c66b7923729 |
| 薪酬 (Package) | `SGD 18000-26000 / 月` |
| 最低年資 (Min Experience) | `8 年` (MCF). 本文寫至少 12 年實作, 且要有 Principal, Staff 或 Architect 的大系統任期 |
| 學歷要求 (Min Qualification) | 未載明 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-11-27) |
| 抓取日期 (Fetched) | 2026-11-27 |
| 建立日期 (Created) | 2026-11-27 |

## 團隊背景 (Team Context)

TradeNet 是新加坡的 National Single Window, 處理進口, 出口與轉口的許可, 每年超過 900 萬件. 系統被收回內部, 以加強技術所有權. 它被標成關鍵資訊基礎設施, 偏好簡單, 耐用, 容易推理與維運的技術, 而不是最新潮流. 工程師要從設計負責到上線. 現在要替換數十年的遺留系統: 把 monolithic Java/J2EE 拆成 cloud-native, 從不完整的舊程式重建沒有文件的業務邏輯, 處理合規與資料治理, 並交給多個政府機關每天使用. 原文寫 Chief Architect 擁有技術一致性, 權威是技術不是管理. 團隊每天使用 AI 輔助開發, 含 LLM 與 agentic 工具做規格, 生成與測試.

## 崗位職責 (Responsibilities)

架構與技術方向:

- 訂 TradeNet 的整體架構: 服務拆分, 資料架構, API 合約, 基礎設施模式.
- 做跨團隊有約束力的技術決策, 解決跨 squad 爭議, 擁有 architecture decision record.
- 為不能停機的系統設計故障隔離, blast-radius 控制, 防禦性 API 與優雅降級.
- 定義護欄, 合約與模式, 讓各隊獨立交付又不漂移.

遺留現代化:

- 領導拆解與取代 monolith 的技術策略, 決定哪裡 strangler, 哪裡重寫, 哪裡不動.
- 用不完整的舊程式重建業務邏輯: 原始碼分析, 文件考古, 相依追蹤, AI 輔助逆向.
- 在合規與資料治理約束下決定什麼能遷, 如何遷, 何時遷.

實作與 AI:

- 寫架構文件, 設計規格與 RFC.
- 跨 squad review 程式與設計, 尤其是整合邊界與基礎元件.
- 在團隊承諾前先做關鍵技術的原型.
- 領導困難的上線與專案級技術問題的 root cause analysis.
- 推動用 AI/LLM 做遺留分析, 生成, 測試與文件, 並訂 AI 產出的評估, 歸屬與品質標準.
- 把 agentic AI 推進到架構與分析, 而不只是程式自動完成.

技術領導:

- 用技術可信度領導, 不是用頭銜. 解決跨 squad 爭議並取得雙方接受.
- 在技術債與遷移時程之間做可見的取捨.
- 培養各 squad 的 technical lead, mentor 資深工程師.
- 對專案級的順序, 風險, 可行性與轉向提供技術意見, 並在含糊時取得主管對技術方向的一致.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` - 原文 `What we are looking for`:

- 至少 12 年實作軟體工程, 且有相當時間以 principal, staff 或 architect 做大規模系統, 不是純管理軌.
- 做過 5 個以上團隊, 40 名以上工程師的整體技術領導, 訂別人要遵守的架構, 但不直接管理人.
- 深入做過遺留現代化: 拆 monolith, 離開 on-prem, 從不完整或沒有文件的系統重建業務邏輯.
- 扎實的 cloud-native 架構: 服務設計, 事件驅動, API-first, infrastructure-as-code, 最好是 AWS.
- 能在含糊下做困難的技術決定, 轉向專案, 解決跨團隊爭議, 並讓主管接受技術方向.
- 為不能停機的系統設計防禦性架構: 故障隔離, 合約執行, blast-radius 控制.
- 現代後端要能動手. 專案使用 Kotlin, 但重點是 Java/JVM, PostgreSQL 與 cloud-native 工具.
- AI/LLM 輔助工程要超過程式自動完成, 含逆向流程, agentic workflow, 或架構層的 AI 分析.
- 書面技術溝通要強, 架構文件與 RFC 要能被團隊直接實作.

`加分要求 (Preferred)` - 原文 `Good to have`:

- 新加坡政府技術體系: GovTech, SGTS, IM8/CSA.
- 貿易, 海關, 監管或金融平台.
- 帶過人 (team lead, EM), 用於 mentor 與影響. 本職仍是 IC.
- 資料治理與合規約束如何塑造架構: data residency, 分類, audit trail.
- 熟悉即將遷離的 Java/J2EE 遺留生態.

`其他條件 (Other)`:

- Equal opportunity. 福利含休假與員工健康, 以及依角色的彈性工作.
- 介紹頁: tech.gov.sg, 職涯頁 go.gov.sg/GovTechCareers.
- MCF 職級為 Senior Management, 與原文 IC, 非管理的寫法並列, 面試要對一下真實編制.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| Principal / Staff 職稱與 5 隊, 40 人以上的架構所有權 | 規模 / 職級 | 不能用短期專案補成任期. 只能把 ByteDance 跨團隊範圍寫準, 不放大 | 不可在數月內補成這級 |
| Java/J2EE monolith 的 strangler 與業務邏輯考古 | 技能 | 讀公開的現代化案例, 整理自己遷移經驗哪裡不是這件事 | 數週可談, 不能變成做過 |
| 可獨立執行的架構文件 | 舉證 | 把錢包資料平台的一次設計寫成對外可讀的短 RFC | 2 週 |
| 政府體系與貿易領域 | 技能 | 只在決定要投時補 TradeNet 公開背景 | 數週詞彙 |

`缺了會怎樣`:

原文把 12 年裡的 principal/staff/architect 時間, 和 40 人跨團隊, 寫成尋找條件的前兩條. 沒有這兩條, 後面的 AWS 與 Java 不會把履歷拉過 Principal 篩選. 面試若發生, 價值是看政府如何招首席技術角色, 不是預期錄取.

`怎麼補`:

不要為這檔假裝升到 Principal. 最高槓桿是一份誠實的範圍說明: 你協調過哪些團隊, 人數是多少, 哪些決定是你拍板. 若數字到不了 5 隊與 40 人, 這檔就保持不主投.

`值不值得轉向`:

不值得為了 TradeNet 把職涯主線改成政府遺留現代化. 值得留下的是門檻本身: 國家關鍵系統的 Principal 要的是跨隊架構任期, 不是 12 年實作加雲端工具. 薪資高, 但缺口是職級, 不是薪能補償的技能.

## 角色評估 (Role Assessment)

`評估日期`: 2026-11-27

| 面向 | 判斷 | 依據 |
| --- | --- | --- |
| 真實職級 | 標題 Principal, 正文稱 Chief Architect, MCF 為 Senior Management. 範圍是整個重建專案的技術一致性 | `原文` |
| 影響範圍 (Scope) | 全國貿易許可系統, 每年 900 萬件以上, 多個政府機關每日依賴 | `原文` |
| 組織位置 | 把關鍵系統收回內部並重建. 是現代化專案, 不是維運一個小服務 | `原文` |
| 業務壓力 | 技術所有權與長期可維護, 以及不能停機. 開缺是為了重建, 不是原文所寫的補洞 | `原文` |
| 成長天花板 | 這已經是專案技術頂點. 往上是更大的政府系統或工程管理, 職缺說權威不是管理 | `原文`; `推論` |
| 風險與紅旗 | 高自主等於責任集中在架構決定. 遺留程式不完整. 職稱, Chief Architect 與 MCF Senior Management 三套說法要先對齊, 否則可能是一人扛專案技術 | `原文` |

`角色本質`: 國家貿易單窗重建的首席技術 IC, 工作是跨隊架構與遺留置換, 不是 hands-on 為主的 Senior.

## 機會 (Opportunities)

- `能力資產`: 若做成, 會有國家關鍵系統, monolith 置換與跨 40 人技術決策的證據. 這是現在履歷沒有的規模.
- `軌道轉換`: 從企業與互聯網平台轉到政府關鍵系統架構. 不是客戶面向.
- `市場訊號`: GovTech 同時掛 Principal 與 Staff/Principal. 這張把幅度寫死成 5 隊與 40 人, 比只寫年資的 Staff 貼文更硬.
- `槓桿與網絡`: 新加坡公共部門數位系統的業主機關, 接觸專案領導, TechOps 與多個機關. 品牌在公共部門內部, 不是跨國科技公司.

## 路線圖 (Roadmap)

`投遞前 (0-2 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 列出 ByteDance 與 Change Healthcare 實際影響的團隊數與人數 | 3 天 | 數字寫得比 5 隊 40 人小也不改 |
| 決定不主投, 只有範圍說明經得起問才送 | 1 週 | 有書面去留 |
| 若送, 附一頁資料落地架構, 對上 residency 而不是貿易 | 1 週 | 加分項有材料, 硬性缺口不被掩蓋 |

`面試 (2-6 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 準備一次你拍板, 別人執行的技術決定, 含反對意見 | 面試前 | 故事裡的人數與職稱真實 |
| 準備 monolith 題時先說自己沒做過 J2EE strangler | 面試中 | 改講機房與資料遷移的邊界 |
| 反問 Chief Architect 與本職缺是否同一個人 | 第一輪 | 編制清楚再繼續 |

`到職 90 天`:

| 階段 | 可交付成果 | 對準的業務壓力 |
| --- | --- | --- |
| 30 天 | 讀懂一條許可流程與現有拆分提案, 列出會讓系統停機的整合點 | 不能停機的重建 |
| 60 天 | 寫一份被 squad 能執行的邊界合約或 ADR | 跨隊不要架構漂移 |
| 90 天 | 對一個遺留子域給出 strangler, 重寫或不動的建議, 並標合規限制 | 現代化策略要可執行 |

`1-3 年`:

```mermaid
flowchart LR
    A["現在: Tech Lead"] -->|"幅度仍差兩級"| B["TradeNet Principal"]
    B -->|"跨隊 ADR 被採用"| C["下一個國家系統架構"]
    B -->|"若改走管理"| D["專案工程管理"]
```

到達下一步所需的證據:

- 多個 squad 遵循的架構合約, 以及一次公開的爭議裁決.
- 遺留置換的階段結果, 含什麼沒有重寫.
- 這些證據在入職前不存在, 所以圖的前提是已經錄取, 不是現在就該走這條.

## 我的對位敘事 (Positioning Angle)

若投, 第一段只講 12 年實作, Java, AWS 與 infrastructure as code, 以及資料落地合規. 第二段主動給出團隊幅度的真實數字, 並說明沒有 Principal 職稱, 沒有 J2EE monolith 重建. 不要把 ByteDance 跨團隊協調說成 40 人的首席架構. AI 放最後, 承認是個人規模, 沒有用來逆向遺留系統. 這份敘事的成功標準是不被誤解, 不是提高錄取率.
