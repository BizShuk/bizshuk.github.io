# General Business Engineer Career Roadmap (Junior -> Director)

以 [Resume.md](../../resume/Resume.md) 為事實基準, 建立通用商業後端, 全端與核心領域系統工程師 (Product Backend / Full-Stack / Core Domain Systems) 從 **Junior -> Mid -> Senior -> Staff -> Principal / Engineering Manager -> Director** 的完整職涯晉升地圖.

- [互動式網頁版 (index.html)](index.html)
- [深度技術, 架構與組織設計實戰指南 (guide.md)](guide.md)

---

## 1. 履歷起點與誠實邊界 (Baseline & Honest Boundaries)

> 本路線圖對應通用軟體產品公司 (SaaS, 電商, FinTech, 平台型網際網路企業) 的工程體系, 用來校準個人目前座標, 下一步晉升門檻, 以及 Staff+ 雙軌分岔後的長遠定位.

### 1.1 履歷可兌現的優勢 (Direct Leverage from Resume.md)

| 履歷事實 | 對應商業工程階梯位置 | 可直接兌現的核心價值 |
| --- | --- | --- |
| ByteDance 錢包資料層 (~`5M QPS` 全球 / ~`2M QPS` 單 DC, `99.99%` SLO, `2x` 壓測) | `Senior -> Staff IC` | 大規模核心領域系統 (交易/帳務/對帳), 高可用分片設計, 跨團隊無職權推動 |
| ByteDance 跨區合規路線圖 (EU 遷移 -> 全球換區 -> Data SDLC -> 跨 DC 備援, 維護成本降 `2` 個職等) | `Staff IC` 主軸證據 | 多年期技術路線圖定義, 刻意短期解與債務償還機制, 平台化抽象落地 |
| Change Healthcare `5` 人 Tech Lead + 共用框架 (EventBus, Secret Manager, AWS Lambda) + `30+` 場面試 | `Senior / Staff / EM` 橋接 | 團隊 Code Review 標準建立, 共用 SDK 抽象, 小團隊交付管理與人才評估 |
| TSMC MLOps GPU 排程器 + 專案拆解 + 測試覆蓋率 `>90%` / 函式 `<30` 行標準 | `Senior / Staff` 工程紀律 | 技術專案管理 (TPM 角色), 資源受限調度與工程品質標準化 |
| Gamesofa 遊戲與 BI 開發 (`A/B testing`, 資料管線) + 個人 iOS/AI Agent SDK 產品交付 | `Product / Full-Stack` 敏銳度 | 實驗驅動開發, 漏斗數據思維, 端到端獨立產品從 0 到 1 上線能力 |
| `12+` 年 Go (`Kitex/gRPC`) + Java (`Spring Boot/Batch/Data`) 雙語 + ~`100` 場面試 | `Staff+` 廣度基準 | 跨技術棧架構審查, 招募校準與組織級技術選型判斷力 |

### 1.2 誠實邊界 (Do Not Claim)

嚴格對齊 [Resume.md](../../resume/Resume.md) 與 [competency_multiyear_roadmap.md](../../resume/docs/interview/competency_multiyear_roadmap.md), 避免在面試或角色定位時過度宣稱:

- **直接帶人管理幅度上限為 `5` 人 (Change Healthcare)**: ByteDance 的跨團隊影響力來自"平台框架與 Data SDLC 被其他業務線自願採用", 沒有直接匯報線. 應徵 `Senior EM` 或 `Director` 必須坦誠說明實際直線管理經驗僅限 `5` 人團隊, 宜先以 `Staff IC` 或 `EM (單一團隊 6-10 人)` 為落點, 再向上擴展多團隊管理幅度.
- **Payment Branch 誠實邊界 (PCI-DSS QSA 與卡組織收單)**: 具備大規模錢包資料層 (~`5M QPS` / `99.99%` SLO / 對帳與交易一致性) 實戰, 但**無主導 PCI-DSS QSA 官方認證稽核**或**直接對接 Visa / Mastercard 卡組織清結算 (Card Scheme Acquiring / ISO 8583)** 的生產履歷; 面試 Payment Gateway 職缺時以"PSP 編排, 冪等狀態機, Vault/Tokenization 架構設計"對位, 不冒充卡組織收單專家.
- **缺少 B2B SaaS 商業化端到端營收 (P&L) 主導權**: 過去核心經驗偏向資金/資料底層基礎設施與企業系統遷移, 缺少與 CRO / Growth PM 深度綁定定價策略, 訂閱續約漏斗 (ARR / NDR) 的實戰紀錄; 應以"錢包交易對帳 + 遊戲 A/B 測試"作為類比橋接, 不可冒充資深 Growth / Billing 產品架構師.
- **前端工程定位為"可獨立交付的 Working Knowledge", 非 Staff Frontend 專家**: 具備 HTML5, JavaScript, ReactJS, AngularJS 實務經驗, 但現代大型前端效能調校, Design System 治理與複雜狀態架構屬於補強項.
- **禁止虛構商業指標**: 不可捏造未實際掌握的產品轉換率, 營收金額或用戶留存數字; 敘事中只引用履歷已驗證的數據 (`5M QPS`, `99.99% SLO`, `2x` 壓測, `50%` 擴容, `2` 個職等成本降幅, `>90%` 覆蓋率, `5` 人團隊).

---

## 技能樹總覽 (Skill Tree Diagram)

下方技能樹同時呈現 **Core Business (核心商業系統)** 與 **Payment Branch (Wallet & Payment Gateway)** 的前置依賴關係, 以及 `Senior -> Staff -> Principal IC / EM -> Director` 的雙軌分岔演進路徑:

```mermaid
flowchart TD
    subgraph T1["Junior (0-2 yrs)"]
        JR_API["Core: Clean CRUD, REST/gRPC & Cursor Pagination"]
        JR_DB["Core: SQL Indexing, Unit Tests & Git/CI"]
        JR_PAY["Payment: int64 Minor Units & Basic Idempotency"]
    end

    subgraph T2["Mid (2-4 yrs)"]
        MID_MOD["Core: E2E Feature, Testcontainers & Feature Flags"]
        MID_OPS["Core: RED Metrics, Trace Debugging & PM Specs"]
        MID_PAY["Payment: PSP Webhook HMAC, Backoff & DLQ"]
    end

    subgraph T3["Senior (4-8 yrs)"]
        SR_DDD["Core: DDD Bounded Contexts, Aggregates & Cache"]
        SR_SAGA["Core: State Machine CAS, Outbox & Kafka/Saga"]
        SR_WALLET["Payment: Wallet Double-Entry Ledger & Hot-Account Sub-bucketing"]
        SR_GW["Payment: Gateway Idempotency Hash & Read-Timeout Compensation"]
    end

    subgraph T4["Staff (8-12+ yrs)"]
        STF_PLAT["Core: Cross-Team RFCs, Multi-Tenancy & Debt Sunset"]
        STF_PAY["Payment: Multi-PSP Smart Routing, T+0/T+1 Reconciliation & PCI Vault"]
    end

    subgraph T5["Principal IC vs EM Dual-Track Fork"]
        PRI_ARCH["Principal IC: Modular Monolith vs Microservices & Build-vs-Buy"]
        EM_LEAD["EM: 1-on-1, Hiring Rubric, 70/20/10 Capacity & Delivery"]
        PAY_GOV["Payment: Cross-Region Settlement & Compliance Governance"]
    end

    subgraph T6["Director (Org & Strategy)"]
        DIR_ORG["Director: ARR/NDR Tech Alignment, Team Topologies & M&A Consolidation"]
    end

    JR_API --> MID_MOD
    JR_DB --> MID_MOD
    JR_DB --> MID_OPS
    JR_API --> JR_PAY
    JR_PAY --> MID_PAY

    MID_MOD --> SR_DDD
    MID_OPS --> SR_SAGA
    MID_MOD --> SR_WALLET
    MID_PAY --> SR_GW
    MID_OPS --> SR_GW

    SR_DDD --> STF_PLAT
    SR_SAGA --> STF_PLAT
    SR_SAGA --> SR_GW
    SR_WALLET --> STF_PAY
    SR_GW --> STF_PAY
    SR_WALLET --> STF_PLAT

    STF_PLAT --> PRI_ARCH
    STF_PLAT --> EM_LEAD
    STF_PAY --> PRI_ARCH
    STF_PAY --> PAY_GOV

    PRI_ARCH --> DIR_ORG
    EM_LEAD --> DIR_ORG
    PAY_GOV --> DIR_ORG
```

---

## 2. 完整職涯階梯總覽 (Junior -> Director)

### 2.1 職級與影響力演進 (Progression Overview)

```
[Junior (L3)] -> [Mid (L4)] -> [Senior (L5)] -> [Staff (L6)]
                                                    |
                         +--------------------------+--------------------------+
                         | (IC 專家軌)                                         | (管理軌)
                         v                                                     v
                 [Principal (L7 IC)]                              [Engineering Manager (M1/M2)]
                         |                                                     |
                         +-------------------------> [Director (D1 / VP Eng 預備)] <---+
```

### 2.2 職級能力矩陣 (Level-by-Level Matrix)

| 職級 | 負責範圍 (Scope of Ownership) | 核心技術與領導力 (Core Competencies) | 關鍵交付物 (Key Deliverables) | 衡量指標 / KPIs | 晉升訊號 (Promotion Signals) 與反模式 (Anti-Patterns) |
| --- | --- | --- | --- | --- | --- |
| **Junior**<br>(0-2 年) | 單一任務 (Ticket) 或明確子功能; 需導師提供技術方向與拆解 | 乾淨 CRUD 與 REST/gRPC API 基礎; 關聯式 DB 查詢與索引概念; 單元測試與基礎除錯; Git/CI 流程; 主動提問與釐清需求 | 通過審查的 PR; 清楚的 Bug 修復與測試案例; 基礎文件與 Runbook 補充 | PR 返工率, 測試覆蓋率, 任務按時交付率, 線上低級錯誤頻率 | **訊號**: 能獨立完成明確任務, 遇到卡關先查 Log/文件再精準提問, 接受 Review 回饋快速修正.<br>**反模式**: 不寫測試直接提 PR, 盲目複製貼上不理解邊界條件, 卡關超過半天不求助, 忽略本地與環境差異. |
| **Mid**<br>(2-4 年) | 完整功能模組 (Feature) 或小型服務; 能與 PM / Designer 協作釐清模糊需求 | API 契約設計 (分頁/錯誤碼/向後相容); DB Schema 設計, 複合索引與交易隔離層級; 整合測試 (Testcontainers/Mock); Feature Flag 灰度發布; 生產環境日誌與指標排障 | 端到端 Feature 上線 (含監控與回滾方案); 模組技術規格書 (Mini-Design Doc); 基礎 On-call 事故處置與 Postmortem | Feature 上線零重大回滾, 模組 P95 延遲與錯誤率, On-call MTTR, 需求邊界遺漏率 | **訊號**: 在沒有保姆式指引下端到端交付中型需求; 主動補齊邊界案例與 Feature Flag; 開始給同儕有建設性的 Code Review.<br>**反模式**: 過度設計 (Over-engineering) 簡單需求, 只管寫 Code 不看線上指標, 需求沒問清楚就動工導致重做. |
| **Senior**<br>(4-8 年) | 整個服務或核心業務子系統 (Sub-domain); 指導 Junior/Mid 並協調跨端協作 | DDD (Bounded Context, Aggregate, Invariant); 狀態機與冪等性 (CAS, Outbox, Saga); 快取一致性與防擊穿; MQ 非同步解耦 (Kafka/RocketMQ); A/B 實驗與漏斗埋點; 跨服務效能調校 | 核心領域系統架構設計文件 (RFC); 高可用與容量壓測報告; 團隊測試/Code Review 標準; 技術債清理計畫 | 服務 SLO (`99.9%+` / `99.99%`), P99 延遲, 變更失敗率 (CFR), 帶動同組交付效率與事故下降 | **訊號**: 能在模糊商業目標下定義系統邊界; 預見併發/一致性/擴展性風險; 讓整個團隊 (而不只是自己) 產出更穩更快.<br>**反模式**: 成為系統單點瓶頸 (Hero Syndrome), 為了炫技引入不必要的微服務或新框架, 拒絕做沒有光環的維運與對帳工作. |
| **Staff**<br>(8-12 年+) | 跨多個團隊或整條產品線的架構與技術平台; 無職權技術領導 | 跨 Bounded Context 領域建模與事件契約治理; 多租戶與計費/金流/訂單骨幹抽象; 跨團隊 RFC 推動與共識建立; 系統性技術債償還策略 (Strangler Fig); 業務指標與技術路線圖對齊 | 跨團隊共用的平台/SDK/SDLC 規範; 多年期演進路線圖; 高風險系統重構或跨區遷移方案; Staff 級架構評審把關 | 跨團隊框架採用率, 跨服務開發/維運成本降幅 (如人力職等節省), 跨系統 P0 事故歸零, 關鍵專案如期落地 | **訊號**: 解決"沒有人明文指派但全組織都痛"的結構性問題; 設計的抽象讓別的團隊"用了比自己寫更省事"; 懂得何時選短期解並把債還掉.<br>**反模式**: 象牙塔架構師 (只寫 PPT/RFC 不落地), 無法用商業價值說服 PM/主管, 只顧追求技術純潔性而拖慢關鍵合規或營收上線. |
| **Principal (IC)**<br>(12 年+) | 全公司級技術願景, 跨事業群核心領域邊界與 2-3 年架構賭注 | 單體 vs 模組化單體 vs 微服務演進治理; Build vs Buy 總擁有成本 (TCO) 與供應商鎖定對策; 併購後系統整併與跨區域合規架構; 影響 VP/CTO 級技術決策 | 公司級技術策略白皮書; 核心平台/領域邊界重組藍圖; 重大 Build-vs-Buy 評估決策; 培養多位 Staff IC | 公司研發整體交付槓桿, 雲端與 infra COGS 佔營收比, 跨產品線重大技術風險消弭, Staff 級人才育成數 | **訊號**: 技術判斷直接影響公司 2-3 年的競爭壁壘與毛利率; 能把複雜的系統與組織耦合拆解成清楚的演進路徑.<br>**反模式**: 與業務營收脫節, 強推不合時宜的技術大重寫 (Big Bang Rewrite), 無法向下與一線工程師對齊實作細節. |
| **Engineering Manager**<br>(管理軌, 1-2 個團隊 6-15 人) | 單一至兩個 Stream-aligned 團隊的人員成長, 交付節奏, 招募與團隊健康度 | 1-on-1 教練與績效評估; 敏捷節奏與產能規劃 (Product / Tech Debt / KTLO); 與 PM 共創季度目標; 招募面試設計與 Onboarding; 衝突調解與心理安全感建立 | 穩定的季度路線圖交付; 清晰的團隊 Hiring Bar 與晉升推薦檔案; 跨部門對齊機制與透明的 Sprint/SLO 儀表板 | 團隊留任率, 招募達標與 Onboarding 速度, 季度關鍵目標 (OKR) 達成率, 團隊 DORA 指標 (部署頻率/Lead Time/MTTR) | **訊號**: 團隊在沒有你親手寫 Code 的情況下交付品質依然上升; 能把商業優先序清楚轉譯成團隊脈絡; 勇敢處理低績效問題.<br>**反模式**: 微觀管理 (Micromanagement) 搶 Senior 的技術決定權, 只當傳聲筒不擋無理需求, 迴避艱難的績效對話. |
| **Director**<br>(多團隊 / 組織級, 25-80+ 人) | 多個工程團隊 (管理數名 EM 與 Staff/Principal IC); 產品線工程預算, 組織拓撲與商業結果 | 商業-技術對齊 (ARR, NDR, Conversion, Gross Margin 轉化為工程投資組合); Team Topologies 組織拓撲設計; 季度/年度 Headcount 與預算分配; EM 與 Staff IC 雙核協作治理; 併購整併與風險合規治理 | 年度工程組織設計與 Headcount Plan; 投資組合配比 (70/20/10); EM/Staff 雙軌績效校準機制; 高階主管週/季報 (Exec Memo) | 組織級業務結果 (ARR/轉換率/毛利率貢獻), 跨團隊交付可預測性, 關鍵人才梯隊健康度 (EM/Staff 密度), 安全與合規零重大違規 | **訊號**: 透過調整組織邊界與投資比例 (而非自己寫設計文件) 解決跨部門摩擦; 能用財務與商業語言與 CEO/CFO/CPO 對話.<br>**反模式**: 跳級介入一線技術細節奪走 EM/Staff 權責, 把人頭擴張當成唯一解法, 只報喜不報憂掩蓋交付與技術債風險. |

---

## 3. Staff+ 雙軌分岔設計 (Dual-Track Fork)

當工程師到達 **Senior (L5)** 後, 職涯出現關鍵分岔: **兩條路不是誰管誰的上下級關係, 而是同等級但槓桿點不同的分工**.

| 比較維度 | IC 專家軌 (`Staff -> Principal -> Distinguished`) | 管理軌 (`EM -> Senior EM -> Director`) |
| --- | --- | --- |
| **核心槓桿點** | 透過架構, 平台抽象, 技術標準與關鍵難題攻堅放大百人研發效能 | 透過組織結構, 人才招募/留任, 產能分配與跨部門對齊放大團隊產出 |
| **日常時間分配** | 系統設計/RFC 審閱 (35%), 核心程式與原型驗證 (25%), 跨團隊協調對齊 (25%), 技術指導與面試 (15%) | 1-on-1 與人才發展 (30%), 跨部門與 PM 對齊規劃 (30%), 招募與績效校準 (20%), 交付與風險追蹤 (20%) |
| **權威來源** | 專業可信度 (Credibility), 問題定義能力, 讓他人"自願採用"你的設計 | 正式匯報線 (Reporting Line), 績效評估與晉升決策權, 預算與人頭配置權 |
| **與另一軌的合作 (The EM-Staff Partnership)** | Staff/Principal 負責"做什麼技術決定才對, 系統邊界怎麼劃", 不越權決定個人考績 | EM/Director 負責"誰來做, 何時交付, 資源怎麼配, 團隊健康度", 不強行拍板底層實作 |
| **常見轉軌陷阱** | 以為升 Staff 就是"寫更多更難的 Code", 忽略跨團隊溝通與商業取捨 | 剛轉 EM 放不下寫程式的即時成就感, 變成"Super Tech Lead"搶光團隊成長空間 |
| **對位 Shuk 現況** | **最高勝率主軌**: ByteDance 6 階段合規路線圖 + Change Healthcare 共用框架完全屬於 Staff IC 證據 | **可漸進橋接**: 具 `5` 人 Tech Lead 與 `~100` 場面試經驗; 若走管理軌須先補實 8-10 人完整 EM 週期 (含考績/PIP/Headcount) |

---

## 3.5 Payment Branch: Wallet & Payment Gateway 專業分軌

當工程師從通用商業系統切入**金流, 電子錢包與支付閘道 (FinTech / 電商交易平台 / 跨國 SaaS 支付中台)** 時, 核心能力要求會從單純 CRUD / 領域建模進一步收斂至**資金零資損, 複式帳本, 冪等狀態機, PSP 智能路由與合規邊界隔離**.

### Payment Branch 職級演進矩陣 (Junior -> Director)

| 職級 | Payment 負責範圍 | 核心交付物 (Wallet & Payment Gateway) | 關鍵指標 / KPIs | 履歷錨點與誠實邊界 |
| --- | --- | --- | --- | --- |
| **Junior** | 單一支付端點或帳務查詢介面 | 實作帶 `Idempotency-Key` 的請款 API, 強制使用 `int64` 最小貨幣單位 (cents/minor units), 驗證 Webhook HMAC 簽章 | 零浮點數算錢缺陷, API 冪等覆蓋率 | 需具備交易原子性與基礎加密驗證衛生 |
| **Mid** | 單一 PSP 串接或錢包 Freeze/Release 模組 | Auth / Capture / Void / Refund 狀態機, PSP Webhook 亂序/重播防禦與 Exponential Backoff + DLQ | Webhook 漏單率, 支付錯誤碼映射準確率 | 理解 Read Timeout 不可直判失敗的基本紀律 |
| **Senior** | 完整錢包帳本服務或 Payment Gateway 核心 | **Double-Entry Ledger** (`accounts` / `journal_entries` / `postings`), 熱點帳戶 **Sub-bucketing / Batch Ledgering**, `RELEASING`/`CAPTURING` 未知態補償 Worker | 帳實一致性 (`Diff = 0`), 熱點帳戶 P99, Gateway SLO (`99.99%`) | **ByteDance 錨點**: `5M QPS` 分片錢包資料層, `99.99%` SLO, 交易一致性與熱點分片取捨 |
| **Staff** | 多 PSP 編排中台, 三方對帳平台與跨區錢包拓撲 | **Multi-PSP Smart Routing** (成本/成功率/熔斷切換), **`T+0` 流式 + `T+1` 批次三方對帳**, **PCI Vault / Tokenization** CDE 範圍最小化, 跨區 Home Region 容錯 | 支付成功率提升 (Auth Rate), 通道費率優化 (MDR), 對帳自動化覆蓋率, 維護成本降幅 | **ByteDance 錨點**: 跨區合規遷移 -> Data SDLC -> 通道收斂降 `2` 個職等; **邊界**: 不宣稱卡組織 ISO 8583 直連 |
| **Principal / EM** | 公司級金流架構藍圖, 風險控制與支付團隊交付 | **Build vs. Buy PSP Orchestrator** TCO 決策, 雙閘道/Vault 退出抽象, 支付/風控/對帳 Stream-aligned 團隊交付節奏與 On-call 治理 | 全平台支付轉換率 (Conversion), 合規零重大缺失, 支付事故 MTTR | **橋接優勢**: Change Healthcare `5` 人 Lead + 共用框架經驗 + 雙語 (`Go/Java`) 跨團隊審查 |
| **Director** | 跨國支付基礎設施組織, 金流牌照/合規治理與毛利優化 | 依多國在地支付 (Local Payment Methods) 與牌照邊界規劃團隊拓撲, 談判 PSP 費率與通道備援投資, 與法務/風控/財務對齊全球化路線圖 | 支付帶動之營收/ARR 成長, 支付通道 COGS 佔比, PCI-DSS / 區域監理零違規 | **誠實邊界**: 明確區分"錢包與跨區資料合規架構"與"PCI-DSS QSA 官方稽核主導 / 卡組織收單牌照營運" |

---

## 4. 各職級學習與執行檢核清單 (Execution Checklist)

### Level 1: Junior (建立工程衛生與可靠交付)
- [ ] **API 與 CRUD 規範**: 實作符合 RESTful 語意或 gRPC Protobuf 規範的 API, 正確區分 `400`/`401`/`403`/`404`/`409`/`422`/`500`, 並為列表端點實作 Cursor Pagination.
- [ ] **關聯式資料庫基本功**: 用 `EXPLAIN ANALYZE` 檢視 SQL 執行計畫, 理解複合索引最左前綴原則並修正一次 N+1 Query 問題.
- [ ] **測試紀律**: 為新功能補齊 Unit Test (表驅動測試 / Mock 外部依賴) 與至少一條真實 DB 的 Integration Test, 拒絕無斷言的空殼測試.
- [ ] **安全上線與基礎除錯**: 使用 Feature Flag 包裹新功能上線, 並能獨立透過 Trace ID / Log / Metrics 定位線上 5xx 錯誤根因.

### Level 2: Mid (端到端模組交付與跨職能協作)
- [ ] **需求拆解與 Mini-Design Doc**: 在寫 Code 前與 PM / Designer 確認所有邊界條件 (空狀態, 權限, 併發, 失敗重試), 產出 1-2 頁設計文件並完成評審.
- [ ] **交易與鎖設計**: 釐清 `READ COMMITTED` vs `REPEATABLE READ`, 能正確處理樂觀鎖版本衝突與避免多表更新順序不一致造成的 Deadlock.
- [ ] **可觀測性與 On-call**: 為自己負責的模組建立 RED (Rate, Errors, Duration) 指標儀表板與可執行告警 (Runbook), 並獨立主導一次線上 Postmortem.
- [ ] **Code Review 品質**: 不只挑排版, 能指出資源洩漏 (連線/Goroutine 未關閉), 缺失 Timeout, 潛在 SQL 慢查詢與向後不相容變更.

### Level 3: Senior (核心領域架構與系統韌性)
- [ ] **DDD 領域邊界劃分**: 針對複雜業務畫出 Bounded Context 與 Context Map, 識別 Aggregate Root 並確保單一 ACID 交易只改動單一 Aggregate.
- [ ] **狀態機與全鏈路冪等**: 實作顯式狀態躍遷矩陣 + CAS 樂觀鎖 + Transactional Outbox (或 Saga 補償), 處理 Timeout 未知態與 MQ 亂序重複消費.
- [ ] **快取架構與壓測**: 設計 Redis + DB 一致性方案與防快取擊穿 (`singleflight`) / 熱點打散策略, 並針對核心路徑執行 `2x` 流量壓測與容量評估.
- [ ] **數據與實驗意識**: 在產品功能中埋入漏斗轉換事件與 A/B 實驗分桶, 能評估技術變動對業務指標與系統資源的雙向影響.

### Level 4: Staff (跨團隊平台抽象與路線圖主導)
- [ ] **跨團隊 RFC 與對齊**: 主導撰寫並推動一份影響 2 個以上團隊的 RFC (涵蓋 Non-Goals, Trade-off 矩陣, 遷移計畫與廢止期限), 成功讓他人自願採用.
- [ ] **多租戶與核心業務抽象**: 設計多租戶隔離 (Pool/Bridge/Silo), 計費/對帳/工作流引擎等高重用基礎設施, 顯著降低新業務線接入的開發維護成本.
- [ ] **戰略性技術債償還**: 實踐"先接線, 後抽象"並透過 Strangler Fig 或通道收斂把歷史短期債還清, 用"節省的研發人日/職等"向管理層量化回報.
- [ ] **培養下一代 Senior**: 透過架構評審, 配對設計與有系統的回饋, 協助至少 1-2 位 Mid/Senior 工程師完成關鍵專案並晉升.

### Level 5A: Principal IC (公司級技術戰略與邊界治理)
- [ ] **2-3 年架構賭注與單體/微服務演進**: 評估目前業務與組織規模下的模組邊界 (Modular Monolith vs Microservices), 制定不拖慢產品迭代的解耦藍圖.
- [ ] **Build vs Buy 決策框架**: 針對支付, CRM, 帳單, Auth 或 AI 平台產出完整 TCO 比較 (合規成本, 鎖定風險, 退出抽象層設計) 並拍板.
- [ ] **跨區域合規 / 併購整併設計**: 主導跨區資料落地, 帳號體系或雙計費引擎合併等高難度組織級技術遷移且業務零停機.

### Level 5B: Engineering Manager (團隊交付, 人才與健康度)
- [ ] **雙週期節奏與產能分配**: 建立清楚的 1-on-1 節奏, 透明化 Feature / Tech Debt / KTLO 產能佔比, 保護團隊免於無序插單.
- [ ] **招募與績效校準**: 設計結構化面試評分表 (Rubric), 主導至少一個完整季度的績效評估, 晉升提名與必要時的績效改善計畫 (PIP).
- [ ] **EM-Staff 夥伴協作**: 建立與組內 Tech Lead / Staff IC 的明確分工協議, 放手讓資深 IC 主導技術設計同時對齊業務交付死線.

### Level 6: Director (商業-技術對齊與組織拓撲設計)
- [ ] **業務 KPI 轉譯投資組合**: 將公司級 ARR, NDR, Conversion 與 Gross Margin 目標轉譯成季度工程資源配置與各團隊 OKR, 用財務與 ROI 語言寫 Exec Memo.
- [ ] **Team Topologies 組織重構**: 依 Conway's Law 診斷跨團隊等待與認知負荷瓶頸, 設計 Stream-aligned, Platform 與 Enabling 團隊邊界與交接契約.
- [ ] **Headcount 規劃與多層管理**: 制定年度 Headcount 與雲端預算計畫, 透過 1-on-1 輔導多名 EM 與 Staff/Principal IC, 建立能自我運轉的工程領導梯隊.

### Payment Branch 專屬檢核 (Wallet & Payment Gateway)
- [ ] **Double-Entry Ledger 與貨幣精度**: 實作不可變複式記帳 (`accounts`, `journal_entries`, `postings` 強制 `SUM(debit) == SUM(credit)`), 全系統以 `int64` 最小貨幣單位計算, 禁絕浮點數.
- [ ] **熱點帳戶與未知超時態**: 掌握餘額分桶 (Sub-bucketing) / 批次合併入帳 (Batch Ledgering) 解法, 並實作 `CAPTURING`/`RELEASING` 中間態與"回調為主 + 有限退避查詢為輔"補償流程.
- [ ] **End-to-End Idempotency & Webhook 防禦**: 實作 `(tenant_id, idempotency_key)` + `request_hash` 衝突檢查 (`422`), 以及 Webhook HMAC-SHA256 恆定時間驗簽, 防重放時間窗, 亂序攔截與 DLQ.
- [ ] **PSP Smart Routing, 三方對帳與 PCI Vault**: 設計依成本/成功率/熔斷切換的 PSP 路由器, `T+0` 流式 + `T+1` 批次三方對帳止損規則, 以及透過 Tokenization Vault 將原始 PAN 隔離出核心 DB 之外.

---

## 5. 推薦延伸閱讀與對照 (Cross-References)

- 技術與架構細節實作見 [guide.md](guide.md): 含 Java vs Go 實作對照, Payment Branch (Wallet & Payment Gateway) 實戰架構, 19 題跨職級面試與系統設計題庫, 以及 Resume 錨點 Grill-Me.
- 若目標轉向高可用金融交易與量化基礎設施, 參考兄弟路線圖 [HFT & High-Availability Trading Systems](../hft/README.md).
- 完整履歷事證與專案時間軸見 [Resume.md](../../resume/Resume.md) 與 [多年期技術路線圖敘事](../../resume/docs/interview/competency_multiyear_roadmap.md).
