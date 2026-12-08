# Wallet & Payment Gateway Career Roadmap (Junior -> Director)

以 [Resume.md](../../resume/Resume.md) 與 [JD Library](../../resume/jd/README.md) 為事實基準, 規劃從現有「大規模錢包資料層 / 對帳 / Go + Java 雙語系統」履歷出發, 切入 **電子錢包帳本 (Wallet & Ledger)、支付閘道 (Payment Gateway / Multi-PSP Orchestration) 與全球金流中台** 的完整技術與職涯進階路線圖.

- [互動式網頁版 (index.html)](index.html)
- [深度架構實戰與 Grill-Me 指南 (guide.md)](guide.md)

---

## 1. 履歷起點與誠實邊界 (Baseline & Honest Boundaries)

> 依據 [jd_role_map.md](../../resume/docs/tutorials/jd_role_map.md): `payments` / `wallet` / `ledger` 是履歷與新加坡職缺庫**相鄰度最高的核心主場**, ByteDance 錢包資料層的 `~5M QPS`、`99.99%` SLO、對帳一致性與跨區 Data SDLC 演進可直接對位 `80-85` 分的 Senior / Staff / Lead 職缺.

### 1.1 可直接兌現的優勢 (Direct Leverage from Resume.md)

| 履歷事實 | 對應金流工程位置 | 可直接兌現的核心價值 |
| --- | --- | --- |
| ByteDance 錢包資料層 (~`5M QPS` 全球 / ~`2M QPS` 單 DC, `99.99%` SLO, `2x` 壓測) | `Senior -> Staff IC` (Wallet / Ledger / Recon) | 熱點帳戶分片 (`user_id` / `order_id`)、狀態機冪等、高可用跨 DC 容錯、重試風暴防禦 |
| 錢包對帳一致性 + 跨區合規 6 階段演進 (EU 遷移 -> Data SDLC -> 通道整併降 `2` 職等) | `Staff IC` 全球化金流骨幹 | 跨區資料落地 (Home Region)、多年期架構演進與長期技術債收斂 |
| Change Healthcare `5` 人 Tech Lead + 共用框架 (EventBus, Secret Manager, Lambda) | `Staff / Lead / EM` 橋接 | 跨服務支付 SDK / ACL 抽象、安全性預設規範與團隊審查標準 |
| `12+` 年 Go (`Kitex/gRPC`) + Java (`Spring Boot/Batch/Data`) 雙語 + ~`100` 場面試 | `Staff+` 金流架構選型 | 高併發閘道 (Go) 與複雜帳務/清算批次 (Java) 雙棧架構審查與人才校準 |

### 1.2 誠實邊界 (Do Not Claim)

嚴格對齊 [Resume.md](../../resume/Resume.md) 與 [competency_multiyear_roadmap.md](../../resume/docs/interview/competency_multiyear_roadmap.md), 面試時守住以下邊界:

- **無 PCI-DSS QSA 官方認證稽核主導經歷**: 具備高度安全與密鑰/合規資料管線實戰, 但未親自主導過 PCI-DSS Level 1 官方外部稽核簽證; 面試時以「Tokenization Vault 隔離 CDE 網域、縮小稽核範圍」架構設計對位.
- **無卡組織收單直連 (Card Scheme Acquiring / ISO 8583) 生產履歷**: 未直接開發 Visa / Mastercard 清算所 ISO 8583 / IPM 直連系統; Payment Gateway 一律定位於 **PSP Orchestration、冪等狀態機與帳務對帳平台**.
- **直接帶人規模上限為 `5` 人**: ByteDance 的跨部門影響力來自平台框架與 Data SDLC 被其他業務線自願採用, 非直線匯報管理.
- **禁止虛構商業或通道數據**: 僅引用已驗證履歷數字 (`5M QPS`、`2M QPS`、`99.99% SLO`、`2x` 壓測、`~50%` 擴容、`2` 個職等維護降幅、`5` 人團隊), 不捏造 Auth Rate、MDR 費率或交易金額.

---

## 2. 新加坡 Wallet & Payment JD 目標矩陣 (取自 pkg/resume/jd)

結合目前 [pkg/resume/jd/](../../resume/jd/) 現有評分最高的金流與錢包職缺:

### 2.1 Wallet / Ledger / FundsCore 核心帳務 (Score 80–85)

| 分數 | 公司 | 職缺 | 角色 / 對位重點 | JD 檔 |
| ---: | --- | --- | --- | --- |
| `85` | TikTok | Backend Software Engineer (Wallet) | 大規模消費者錢包、Go、分片與一致性 (履歷同領域直擊) | [查看](../../resume/jd/tiktok/backend_software_engineer.wallet_tiktok.md) |
| `85` | Grab | Senior Software Engineer, Backend (FundsCore Recon Platform) | 帳務對帳平台 (`T+0/T+1`、Diff 止損與資金核對) | [查看](../../resume/jd/grab/senior_software_engineer.fundscore_recon.md) |
| `84` | Airwallex | Senior Software Engineer - Financial Platform | Client Wallet、Transaction Processing Engine 與 Internal Ledger | [查看](../../resume/jd/airwallex/senior_software_engineer.financial_platform.md) |
| `84` | OKX | Senior Staff Engineer, Payment | 高可用支付中台、跨團隊推動與對帳; 補加密支付語彙 | [查看](../../resume/jd/okx/senior_staff_engineer.payment.md) |
| `82` | Shopify | Senior Software Engineer - Payments (APAC) | Shopify Ledger (payments / payouts / refunds / split accounting) | [查看](../../resume/jd/shopify/senior_software_engineer.payments_apac.md) |
| `80` | OKX | Staff/Senior Java Engineer, OKX Web3 Wallet | Java + 錢包冪等/補償/高可用; 補鏈上交易模型 | [查看](../../resume/jd/okx/staff_senior_java_engineer.okx_web3_wallet.md) |

### 2.2 Payment Gateway / Global Payments / Cards & Issuing (Score 73–85)

| 分數 | 公司 | 職缺 | 角色 / 對位重點 | JD 檔 |
| ---: | --- | --- | --- | --- |
| `85` | Airwallex | Senior Software Engineer, Global Payments | 全球線上支付處理流、合作通道整合與高可用基礎服務 | [查看](../../resume/jd/airwallex/senior_software_engineer.global_payments.md) |
| `80` | ByteDance | Senior Backend Engineer – Global Payment | 收單、撥款、交易監控、支付方式、外匯與會計對帳 | [查看](../../resume/jd/bytedance/senior_backend_engineer.global_payment.md) |
| `80` | Wise | Senior Software Engineer - Cards API team | Platform Issuance / Cards API、發卡與合作夥伴介面 | [查看](../../resume/jd/wise/senior_software_engineer.cards_api.md) |
| `80` | Airwallex | Senior Backend Engineer, Spend | 企業卡、費用、帳單與採購後端 (建在帳戶/支付/Issuing 之上) | [查看](../../resume/jd/airwallex/senior_backend_engineer.spend.md) |
| `78` | Google | Staff Software Engineer, Consumer Payments (Growth) | 跨團隊支付技術主導 (`Uber Tech Lead`); 已投遞 | [查看](../../resume/jd/google/staff_software_engineer.consumer_payments_growth.md) |
| `78` | YouTrip | Staff Software Engineer (YouBiz) | Go 高效能並發後端、企業帳戶與卡片帳務 | [查看](../../resume/jd/youtrip/staff_software_engineer.youbiz.md) |
| `76` | Thunes | Senior Software Engineer (Core) | 跨境支付網路核心路由與清算連結 | [查看](../../resume/jd/thunes/senior_software_engineer.core.md) |
| `74` | Adyen | Team Lead - Software Engineer (Development) | APAC 替代支付 (APM) 平台帶人 Lead; 已內推 | [查看](../../resume/jd/adyen/team_lead_software_engineer.md) |
| `73` | Visa | Staff Software Engineer (VROL Engineering) | 爭議處理 / 拒付 (Chargeback & Dispute) 系統工程 | [查看](../../resume/jd/visa/staff_software_engineer.singapore.md) |

### 2.3 Payment Leadership / SRE / Risk Platform (Score 74–82)

| 分數 | 公司 | 職缺 | 角色 / 對位重點 | JD 檔 |
| ---: | --- | --- | --- | --- |
| `82` | StraitsX | Senior SWE / Tech Lead, Transaction Monitoring | Go 帶小團隊自建交易監控平台、規則引擎與案件系統 | [查看](../../resume/jd/straitsx/senior_software_engineer_tech_lead.transaction_monitoring.md) |
| `80` | Grab | Software Engineering Manager II - Transaction Platform | 高可用交易平台工程管理 | [查看](../../resume/jd/grab/software_engineering_manager_ii.transaction_platform.md) |
| `79` | Airwallex | Engineering Lead, Billing | 新加坡/上海跨區團隊、計費定價與發票平台 | [查看](../../resume/jd/airwallex/engineering_lead.billing.md) |
| `78` | Mastercard | Lead Engineer, SRE (Payments Network) | 核心支付網路 `24/7` 高可用穩定性 SRE | [查看](../../resume/jd/mastercard/lead_engineer_sre.payments_network.md) |
| `74` | Grab | Engineering Manager II, Payments | 支付產品線團隊交付與系統穩定性 | [查看](../../resume/jd/grab/engineering_manager_ii.payments.md) |

---

## 技能樹總覽 (Skill Tree Diagram)

```mermaid
flowchart TD
    subgraph T1["Tier 1 · Junior (0-2 yrs)"]
        JR_UNIT["int64 Minor Units & Basic Idempotency"]
        JR_AUTH["API Contract & Webhook Signature Hygiene"]
    end

    subgraph T2["Tier 2 · Mid (2-4 yrs)"]
        MID_SM["Auth / Capture / Void / Refund State Machine"]
        MID_WH["Webhook HMAC Constant-Time, Replay Window & DLQ"]
    end

    subgraph T3["Tier 3 · Senior (4-8 yrs)"]
        SR_LEDGER["Double-Entry Ledger & Billing Sub-Accounts"]
        SR_HOT["Hot Account Sub-bucketing & Batch Ledgering"]
        SR_GW["Idempotency Hash (409/422) & Timeout State"]
        SR_REFUND["Partial Refund, Fee Rules & Void Reversal"]
    end

    subgraph T4["Tier 4 · Staff (8-12+ yrs)"]
        STF_ROUTE["Multi-PSP Smart Routing & 3DS2 Risk"]
        STF_CS["Clearing & Settlement (C&S), Netting & Payout Rails"]
        STF_RECON["T+0 Streaming + T+1 Batch Three-Way Recon"]
        STF_DISPUTE["Chargeback / Dispute, Rolling Reserve & Clawback"]
        STF_PCI["PCI Tokenization Vault & CDE Minimization"]
    end

    subgraph T5["Tier 5 · Principal / EM (12+ yrs)"]
        PRI_TCO["Build vs Buy PSP Orchestrator & Exit ACL"]
        PRI_GEO["Home-Region Sharding, FX Spread & Marketplace Split"]
    end

    subgraph T6["Tier 6 · Director (Org & Licensing)"]
        DIR_PAY["LPM Expansion, MDR/COGS & PayFac/KYB Governance"]
    end

    JR_UNIT --> MID_SM
    JR_AUTH --> MID_WH
    JR_UNIT --> JR_AUTH

    MID_SM --> SR_LEDGER
    MID_SM --> SR_GW
    MID_SM --> SR_REFUND
    MID_WH --> SR_GW
    SR_LEDGER --> SR_HOT

    SR_HOT --> STF_RECON
    SR_LEDGER --> STF_CS
    SR_REFUND --> STF_DISPUTE
    SR_REFUND --> STF_CS
    SR_GW --> STF_ROUTE
    SR_GW --> STF_PCI

    STF_CS --> STF_RECON
    STF_CS --> PRI_GEO
    STF_DISPUTE --> PRI_GEO
    STF_ROUTE --> PRI_TCO
    STF_PCI --> PRI_TCO
    STF_RECON --> PRI_GEO
    STF_ROUTE --> PRI_GEO

    PRI_TCO --> DIR_PAY
    PRI_GEO --> DIR_PAY
```

---

## 3. 職級能力矩陣 (Junior -> Director)

| 職級 | 負責範圍 (Scope of Ownership) | 核心交付物 (Wallet, Billing, C&S & Gateway) | 關鍵指標 / KPIs | 履歷錨點與誠實邊界 |
| --- | --- | --- | --- | --- |
| **Junior**<br>(0-2 年) | 單一支付端點或帳務查詢介面 | 實作帶 `Idempotency-Key` 的請款 API, 強制使用 `int64` 最小貨幣單位 (cents/minor units), 驗證 Webhook HMAC 簽章 | 零浮點數算錢缺陷, API 冪等覆蓋率 | 需具備交易原子性與基礎加密驗證衛生 |
| **Mid**<br>(2-4 年) | 單一 PSP 串接、退款或錢包 Freeze/Release 模組 | Auth / Capture / Void / Partial Refund 狀態機 (`SUM(refunded) <= captured`), Webhook 亂序/重播防禦與 DLQ | Webhook 漏單率, 退款超退攔截率, 錯誤碼映射準確率 | 理解 Read Timeout 不可直判失敗與 Void vs Refund 費率差異 |
| **Senior**<br>(4-8 年) | 完整錢包/計費帳本服務或 Payment Gateway 核心 | **Double-Entry Ledger** & **Billing Account** (`Available`/`Pending`/`Reserve`/`Fee`), 熱點帳戶 **Sub-bucketing / Batch Ledgering**, 未知態補償與退款手續費拆帳 | 帳實一致性 (`Diff = 0`), 熱點帳戶 P99, Gateway SLO (`99.99%`) | **ByteDance 錨點**: `5M QPS` 分片錢包資料層, `99.99%` SLO, 交易一致性與熱點分片取捨 |
| **Staff**<br>(8-12 年+) | 多 PSP 編排、**C&S 清結算中台**、拒付對帳與跨區拓撲 | **Clearing & Settlement (C&S)** (Gross/Net Netting, Cut-off, `FAST/SEPA/ACH` Payout 退票處理), **Multi-PSP Routing + 3DS2**, **`T+0/T+1` 三方對帳**, **Refund Clawback & Chargeback** 聯動凍結, **PCI Vault** | Auth Rate 提升, 通道 MDR 優化, 結算準時率, 拒付勝訴率與負餘額回收率 | **ByteDance 錨點**: 跨區合規遷移 -> Data SDLC -> 通道收斂降 `2` 個職等; **邊界**: 不宣稱卡組織 ISO 8583 直連 |
| **Principal / EM**<br>(12 年+) | 公司級金流架構藍圖、多幣別 FX 治理與支付團隊交付 | **Build vs. Buy PSP Orchestrator** TCO, **Marketplace Split & PayFac Escrow**, FX Quote Lock 與損益歸因, 雙閘道退出抽象, Stream-aligned 團隊 On-call 治理 | 全平台 Conversion, 資金周轉效率, 合規零重大缺失, 支付事故 MTTR | **橋接優勢**: Change Healthcare `5` 人 Lead + 共用框架經驗 + 雙語 (`Go/Java`) 跨團隊審查 |
| **Director**<br>(多團隊 / 組織級) | 跨國支付基礎設施組織、商戶風險 (`KYB`) 與牌照/毛利治理 | 依多國 LPM、**Rolling Reserve** 風險定價與牌照邊界規劃組織拓撲, PSP 費率談判, 管控 Chargeback Ratio (`< 0.9%`) 與跨法務/財務全球化路線圖 | 支付帶動之營收/ARR 成長, 通道 COGS 佔比, 拒付資損率, 監理零違規 | **誠實邊界**: 明確區分「錢包、計費與 C&S 架構」與「PCI-DSS QSA 官方稽核主導 / 卡組織收單牌照營運」 |

---

## 4. Wallet & Payment Gateway 實戰檢核清單 (Execution Checklist)

### 4.1 帳本與計費帳戶基礎 (Ledger & Billing Account)
- [ ] **整數最小貨幣單位**: 全系統 API, DB (`BIGINT`) 與內部 RPC 統一使用 `int64` minor units (如 USD cents, JPY yen), 禁絕 `float`/`double`.
- [ ] **Double-Entry Ledger & Billing Sub-Accounts**: 實作不可變複式記帳 (`accounts`, `journal_entries`, `postings`), 拆分商戶 `AVAILABLE` / `UNSETTLED_PENDING` / `ROLLING_RESERVE` / `FEE_PAYABLE` 子科目, 單一 Journal 強制 `SUM(direction * amount) == 0`.
- [ ] **熱點帳戶治理**: 掌握餘額分桶 (**Balance Sub-bucketing**, `hash(order_id) % N`) 與非同步批次入帳 (**Batch Ledgering**) 解法及對帳查詢取捨.
- [ ] **Marketplace Split & FX 鎖匯**: 支援多方分帳 (Platform Commission + Sub-merchants + GST/Tax) 與跨幣別 FX Quote Expiry (`fx_quote_id`) 及 Realized FX Gain/Loss 入帳.

### 4.2 C&S 清結算、未知態與三方對帳 (Clearing, Settlement & Recon)
- [ ] **Unknown State (Read Timeout) 隔離**: 實作 `INIT -> FROZEN -> CAPTURING / RELEASING -> CAPTURED / RELEASED` 顯式狀態機 CAS, 收到 Read Timeout 必停留在中間態並由補償 Worker 以「回調為主 + 有限指數退避查詢為輔」收斂.
- [ ] **C&S (Clearing & Settlement) 管線**: 設計批次回傳 Clearing File 解析、Cut-off 切帳視窗、**Gross vs. Net Netting (淨額軋差結算)**、`T+0/T+1/T+N` Payout 撥款 (`FAST`/`GIRO`/`SEPA`/`ACH`/`SWIFT`) 與銀行退票 (Payout Return) 冪等回沖.
- [ ] **T+0 流式 + T+1 批次三方對帳**: 實作訂單狀態、錢包/計費帳戶餘額與外部 Clearing/Settlement 帳單核對; 發現 Diff 優先自動掛起異常單與出金並發 P0 告警止損.
- [ ] **Home-Region 跨區分片**: 依幣別或地區切分 Home Region 同城同步複製 (`RPO = 0`), 避開跨洲分散式鎖 `100-200 ms` RTT.

### 4.3 Payment Gateway、退款、拒付與合規 (Gateway, Refund & Dispute)
- [ ] **End-to-End Idempotency**: 實作 `(merchant_id, idempotency_key)` 唯一索引綁定 `SHA-256(request_payload)`: 同 Key 同 Hash 重播快取, 處理中回 `409`, 改金額/幣別回 `422`.
- [ ] **Refund, Reversal & Clawback 生命週期**: 區分清算前 **Void** (免退貨費) 與清算後 **Partial/Multi Refund** (原子校驗 `refunded + req <= captured`), 處理部分手續費退還規則及分帳商戶 **Refund Clawback / 負餘額追償**.
- [ ] **Chargeback / Dispute 管理**: 實作 `RETRIEVAL -> OPEN -> REPRESENTMENT -> WON/LOST` 爭議狀態機、自動從 `Pending/Reserve` 扣押備付金, 並監控商戶拒付率 (`< 0.9%`) 與 `3DS2` 風險豁免策略.
- [ ] **Webhook 安全與容錯**: Raw Body `HMAC-SHA256` + Constant-Time Compare (`hmac.Equal` / `MessageDigest.isEqual`) + 5 分鐘時間窗防重放, `event_id` 去重 + 狀態機防亂序逆轉 + Exponential Backoff DLQ.
- [ ] **Multi-PSP Smart Routing & PCI Vault**: 依 MDR、Auth Rate、幣別親和性與 Circuit Breaker 動態路由, 並透過 Tokenization Vault 將原始 PAN/CVV 隔離出核心 DB 之外.

---

## 5. 推薦延伸閱讀與對照 (Cross-References)

- 深度技術架構、Java vs Go 程式碼實作、10 題面試與 6 題 Grill-Me 見 [guide.md](guide.md).
- 通用商業後端、組織拓撲與職涯雙軌見兄弟路線圖 [General Business Engineer](../business/README.md).
- 若目標延伸至交易所撮合與量化系統見兄弟路線圖 [HFT & High-Availability Trading Systems](../hft/README.md).
- 完整履歷事證見 [Resume.md](../../resume/Resume.md) 與 [多年期技術路線圖敘事](../../resume/docs/interview/competency_multiyear_roadmap.md).
