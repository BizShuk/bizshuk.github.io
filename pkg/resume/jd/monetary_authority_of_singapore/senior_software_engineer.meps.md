---
company: "Monetary Authority of Singapore"
title: "Senior Software Engineer (MEPS+) (Contract)"
department: "Central Banking & Devt Platforms (CBD), MEPS+"
role_type: ic
role_facing: internal
domain: payments
job_post_id: "MCF-2026-2112192"
url: "https://www.mycareersfuture.gov.sg/job/information-technology/senior-software-engineer-monetary-authority-singapore-dbd932cab5bfa4eb89986ff953224072"
source: mycareersfuture
posted: 2026-11-25
expiry: 2026-12-09
fetched: 2026-11-27
created: 2026-11-27
min_years: 10
education: null
score: 66
status: not_applied
status_updated: 2026-11-27
---
# Monetary Authority of Singapore - Senior Software Engineer (MEPS+)

[← 回到 Monetary Authority of Singapore 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-11-27, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `66 / 100`
>
> `結論`: 央行支付團隊的合約 Senior, 對象是 MEPS+ 與相關支付系統, 工作重心是 code review, 安全掃描確認, 測試自動化, 發布驗證與二線事件, 不是新平台的架構擁有者. Java, SQL, shell, Git, 測試紀律與 Kubernetes 概念有覆蓋. JBoss, Oracle, Selenium 與國家支付作業沒有. 值得投只有在你想要支付系統履歷, 而且接受做到 2028-12 的合約與值班.
>
> `符合的部分`:
>
> - `Java` 應用的設計與實作, 以及 code review: Java 4.5 年, 帶人時做過面試與工程標準. 正式的設計對規格審查流程沒有被寫成職位職責.
> - `SQL` 與 `shell scripting`: SQL 與 Bash 都在履歷上.
> - `Git`: 有 Git, GitLab, GitOps.
> - 測試策略的單元, 整合, 壓力: 履歷有這三類與 90% 以上覆蓋率目標. 功能與安全測試只部分相鄰.
> - `secure coding` 與弱點: JWT, KMS, Fortify. 不是每週掃描治理.
> - `Docker and Kubernetes concepts`: 實際有 Kubernetes, Istio, Docker, 高於原文的 concepts.
> - `modern backend architectures and API design` (重要經驗): 微服務與 API 有.
> - `AWS` 證照是 advantage: AWS Solutions Architect Associate. Java 證照沒有.
> - 年資: MCF 10 年, 履歷 12+ 年.
>
> `不符合的部分`:
>
> - `J2EE, JBoss EAP, Oracle Database`: 核心技術條文點名的應用伺服器與資料庫, 履歷是 Spring 與 PostgreSQL / MongoDB, 不是這套.
> - `Selenium` 與 `Watermelon`: 沒有 UI 自動化. 原文寫 or similar, 但現有測試不是瀏覽器自動化框架.
> - `payment processing, securities settlement` 與大型支付系統架構: 沒有 MEPS+, RTGS 或證券結算. 錢包資料不是支付系統作業.
> - `on-call` 與 `L2` 事件, 含與廠商協調: 履歷沒有值班輪值.
> - 稽核證據, 應變演習與半年一次的發布驗證: 沒有監管機構系統的這類作業.
> - 合約到 2028 年 12 月, 以及可能的體格申報. 這不進覆蓋率, 但影響值不值得.
>
> `投遞前必問`:
>
> - 原文 on-call 仍是佔位符 `[specify, e.g., 1 week per month]`. 問實際頻率.
> - JBoss 與 Oracle 是每天的技能還是只需要看得懂廠商交付.
> - 合約能否轉正, 以及 2028-12 之後的預期.
> - 這個 Senior 的產出是審查與測試, 還是也要寫 MEPS+ 的功能.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Monetary Authority of Singapore |
| 職稱 (Title) | Senior Software Engineer (MEPS+) (Contract) |
| 部門 (Department) | Central Banking & Devt Platforms (CBD), MEPS+ |
| 角色類型 (Role Type) | `ic` · `internal` · `payments` |
| 地點 (Location) | 新加坡, 10 Shenton Way, MAS Building, 079117 (D02). Contract. MCF 職級 `Manager`. 職缺數 1 |
| 職缺編號 (Job Post ID) | `MCF-2026-2112192` |
| 原始連結 (Original Link) | https://www.mycareersfuture.gov.sg/job/information-technology/senior-software-engineer-monetary-authority-singapore-dbd932cab5bfa4eb89986ff953224072 |
| 薪酬 (Package) | `SGD 10000-18000 / 月` |
| 最低年資 (Min Experience) | `10 年` (MCF; 本文技術條目未另寫年資數字) |
| 學歷要求 (Min Qualification) | 未載明 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-11-27) |
| 抓取日期 (Fetched) | 2026-11-27 |
| 建立日期 (Created) | 2026-11-27 |

## 團隊背景 (Team Context)

加入 Central Banking & Devt Platforms (CBD) 的支付團隊, 負責 MAS Electronic Payment System (MEPS+) 與相關支付處理系統的技術品質與作業可靠性. 重心是 code review, 安全發現的評估與確認, 測試自動化的監督, 強化發布的驗證, 稽核支援與應變準備.

## 崗位職責 (Responsibilities)

Code review 與品質:

- 審查內部與廠商的修復與強化, 對照已核准設計及品質與安全標準, 記錄發現, 並依治理建議接受或補救.
- 每週領導程式掃描發現的審查 (靜態分析, 安全掃描), 評估影響, 辨識誤報, 確認修復. 也審查原始碼審查與滲透測試的安全發現.
- 確認新強化的技術方案符合已核准的設計, 效能與安全.
- 為應變演習準備 Software Engineer 任務清單並參加演練. 為稽核準備技術資料與證據.

測試:

- 維護並加強 MEPS+ 測試自動化腳本 (Selenium/Watermelon), 必要時重整測試套, 增加覆蓋, 排除失敗, 演進框架.
- 在上線前驗證 MEPS+ 的強化發布, 原文寫半年一次.
- 與 operations 和 SRE 定義 SLI 與 SLO, 例如交易延遲, 錯誤率, 可用性.

上線與標準:

- L2 上線事件: 調查錯誤, 例外, 告警. 與廠商協調緊急修復. 原文的輪值寫成佔位符 `[specify, e.g., 1 week per month]`.
- 做 root cause, 事後審查與流程改進建議.
- 貢獻 code review 標準, 測試要求與品質指標.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` - 原文 `Core Technical Requirements`:

- 設計並實作過 Java 應用. Java, SQL, shell scripting 要強. 能依設計規格與安全標準做 code review.
- 自動化測試框架的實作, 含 Selenium, Watermelon 或類似. 理解單元, 整合, 功能, 效能, 安全測試. 能維護並演進自動化框架.
- 支援過上線系統, 會除錯與 root cause analysis.
- 理解安全程式, 熟悉程式掃描與弱點評估, 能確認安全發現.
- J2EE, JBoss EAP, SQL/Oracle, Git, shell scripting 的實作經驗.

`加分要求 (Preferred)` - 原文 `Important Experience` 與證照 advantage:

- 上線 on-call, 事件分診與升級.
- 定義並執行品質標準, 測試紀律強.
- 與開發, 廠商, 作業協作, 並管理與排定工作優先順序.
- 支付處理, 證券結算或相關金融系統.
- 熟悉大規模支付架構與整合模式.
- 理解現代後端架構與 API 設計.
- 熟悉 Docker 與 Kubernetes 概念.
- Java, AWS 或相關證照為 advantage.

`其他條件 (Other)`:

- 合約到 2028 年 12 月.
- 截止日後 4 週內通知是否入圍.
- 入圍過程可能要體格申報或進一步評估.
- 特質原文要求注重細節, 能查複雜問題, 能在任何時間回應緊急上線問題, 並與同儕, 廠商, 作業溝通.

## 角色評估 (Role Assessment)

`評估日期`: 2026-11-27

| 面向 | 判斷 | 依據 |
| --- | --- | --- |
| 真實職級 | 標題 Senior Software Engineer, 職責是品質閘, 測試與二線, 不是架構所有權. MCF 標 Manager, 推論為機構職等 | `原文` |
| 影響範圍 (Scope) | MEPS+ 這一個國家支付系統的品質與可靠, 透過審查與測試影響變更能否上線 | `原文` |
| 組織位置 | 央行既有支付系統的工程保證, 含廠商交付. 不是綠地產品 | `原文` |
| 業務壓力 | 半年發布, 稽核, 應變演習, 以及上線事件. 原文沒有寫新系統建置 | `原文` |
| 成長天花板 | 合約到 2028-12. 往上可能是支付系統的資深保證或平台, 職缺沒寫轉正 | `原文` 合約終點; `推論` 之後的職缺 |
| 風險與紅旗 | on-call 句還留著模板佔位符, 代表職責細節沒定稿. 工作型態是審查, 測試與廠商協調, 長期做會讓建造型履歷變薄. 合約與可能的體格審查是流程成本 | `原文` |

`角色本質`: MEPS+ 的品質與二線工程合約, 用 Senior 標題做審查和測試自動化, 不是支付平台的設計負責人.

## 機會 (Opportunities)

- `能力資產`: 國家大額支付系統的發布驗證, 安全掃描治理與 SLO. 這是履歷沒有的監管級支付作業證據.
- `軌道轉換`: 進入央行支付系統. 和商業銀行 Java 職缺不同, 這張的日常是保證而不是功能開發.
- `市場訊號`: 支付系統職缺里, 這張把 Selenium 與 JBoss 寫進核心, 代表遺留企業 Java 仍在國家基礎設施裡.
- `槓桿與網絡`: MAS 作為金融體系的機構品牌. 網絡是廠商, operations, SRE 與稽核, 不是外部客戶.

## 路線圖 (Roadmap)

`投遞前 (0-2 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 確認能接受合約到 2028-12 與未定稿的 on-call | 投遞前 | 不接受就不要投 |
| 準備 JBoss / Oracle / Selenium 的誠實邊界, 對照 Spring, PostgreSQL 與後端測試 | 3 天 | 一頁對照, 不宣稱做過 |
| 問審查職是否仍要寫功能 | 投遞前 | 知道日常比例 |

`面試 (2-6 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 準備 code review 與 Fortify 類發現如何判斷誤報 | 面試前 | 有一個真實安全修復故事 |
| 準備測試策略, 並說明沒有 Selenium | 面試前 | 能講單元, 整合, 壓力如何分工 |
| 反問半年發布的驗證範圍與廠商邊界 | 每輪 | 知道責任停在哪 |

`到職 90 天`:

| 階段 | 可交付成果 | 對準的業務壓力 |
| --- | --- | --- |
| 30 天 | 能獨立完成一次掃描發現的分類, 並寫出接受或補救建議 | 每週安全審查 |
| 60 天 | 修好一組自動化測試失敗, 或補上一小段覆蓋 | 發布前驗證 |
| 90 天 | 參與一次事件或演習, 留下可交給稽核的紀錄格式 | 應變與稽核 |

`1-3 年`:

```mermaid
flowchart LR
    A["現在: 建造型 Lead"] -->|"若接受保證型合約"| B["MEPS+ Senior"]
    B -->|"支付作業可舉證"| C["支付平台工程"]
    B -->|"合約結束"| D["銀行或支付公司 Senior"]
```

到達下一步所需的證據:

- 發布驗證與事件的紀錄, 能說明大額支付的作業約束.
- 不要只累積審查意見, 否則 2028 年離開時缺少建造作品.
- 轉正或下一職要在合約中段就問, 不留到最後一季.

## 我的對位敘事 (Positioning Angle)

先講 Java, SQL, shell, 測試紀律與 Kubernetes, 以及 Fortify 這類安全發現. 立刻說明沒有 JBoss EAP, Oracle, Selenium, 也沒有支付結算值班. 不要把錢包交易資料說成 MEPS+. 第二段說明你理解這是品質與可靠性角色, 不是來做資料平台架構. 合約期限與 on-call 要在敘事外先有個人決定.
