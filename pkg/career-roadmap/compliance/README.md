# Compliance Engineer Career Roadmap (Junior -> Director)

以 [Resume.md](../../resume/Resume.md) 為事實基準, 建立 **Compliance Engineer (GRC Engineering, Privacy & Data Governance, Regulatory & Audit Automation, FinTech / AI Compliance)** 從 **Junior -> Mid -> Senior -> Staff -> Principal / Engineering Manager -> Director** 的完整職涯晉升路線圖.

- [互動式網頁版 (index.html)](index.html)
- [深度技術架構, 多框架控制與 Grill-Me 實戰指南 (guide.md)](guide.md)

---

## 1. 履歷起點與誠實邊界 (Baseline & Honest Boundaries)

> 本路線圖將傳統"人肉填表與截圖稽核"的 GRC 工作, 轉化為現代軟體組織所需的 **Compliance-as-Code / Privacy Platform / Regulatory Automation** 工程軌道, 並嚴格對照 [Resume.md](../../resume/Resume.md) 校準個人優勢與誠實邊界.

### 1.1 履歷可直接兌現的優勢 (Direct Leverage from Resume.md)

| 履歷事實 | 對應 Compliance Engineering 職級與價值 | 可直接落地的領域場景 |
| --- | --- | --- |
| ByteDance 期限驅動的 **EU Data Migration** -> 推廣為 **Global Change-Region Compliance** (`2023/01 - 2026/08`) | **Staff IC 主軸證據**: 在異地雙活與最終合規一致性 (Eventual Compliance Consistency) 下交付跨區域資料落地與換區能力 | Data Residency, Cross-Border Governance, GDPR Art. 44-49 |
| ByteDance **Data SDLC 平台化**與高抽象遷移通道整併 (讓非錢包業務線自願採用, 維護成本降 `2` 個職等) | **Staff+ Paved Roads**: 把 Residency, Retention 與合規一致性內建為資料生命週期屬性, 而非一次性專案 Checklist | Privacy Engineering, Data Governance, Policy-as-Code |
| ByteDance 錢包對帳與交易一致性 (~`5M QPS` 全球 / `99.99%` SLO) | **Senior / Staff FinTech Controls**: 複式記帳不可變性, 自動化三方對帳, Processing Integrity 審計可追溯性 | SOX ITGC, SOC 2 Processing Integrity, 金融監管帳務稽核 |
| Change Healthcare (`US Healthcare, remote`) `Spring Secret Manager` plugin + `AWS KMS` in Jenkins CI + JWT unsubscribe + `Fortify` 修復 (`2017/02 - 2021/09`) | **Senior Security & Privacy Controls**: HIPAA-adjacent 醫療軟體安全控制落地, 金鑰生命週期治理與 SAST 弱點閉環 | HIPAA / SOC 2 Security & Confidentiality, Secret & Key Governance |
| TSMC (`Argo CD` GitOps + `Terraform`) & Droi (`Git as Single Source of Truth`) + `>90%` 測試覆蓋率標準 | **Change Management Control**: 透過不可變基礎設施與 PR 審批流確保所有生產變更可追蹤, 可重現, 無繞過手動改動 | SOC 2 CC8 / ISO 27001 變更管理, SOX ITGC |
| Change Healthcare `5` 人 Tech Lead (`30+` 場 / 累積 `~100` 場面試) + 獨立開發多模型 AI Agent SDK (`2026/06 - present`) | **Staff / EM 橋接 + AI Governance 預備**: 跨團隊標準制定, 人才評估能力, 以及從底層理解 LLM API / 資料流 / 供應商隔離 | EM 預備線, AI Compliance / LLM PII Scrubbing & Guardrails |

### 1.2 誠實邊界 (Honest Boundaries - Do Not Claim)

嚴格遵守不誇大, 不捏造原則, 以下領域在面試與職缺對位時必須誠實界定:

- **不冒充法定稽核師 (CISA / ISO Lead Auditor) 或法務顧問 (Legal Counsel)**: 過去角色為核心後端與資料平台 Tech Lead, 具備將合規與資料落地需求工程化落地的實戰能力, 但不持有外部審計簽章資格, 亦不負責法條解釋與監管訴訟決策.
- **Change Healthcare 為 HIPAA-adjacent 工程實作, 非公司法定 DPO**: 熟稔醫療雲端專案的 Secret Manager, KMS, 稽核日誌與 Fortify 安全修補, 但並未以 Privacy Officer 身分主導過全公司 HIPAA / HITRUST 外部稽核簽核.
- **尚未主導過歐盟 AI 法案 (EU AI Act) 正式送審或跨多國金融牌照取照專案**: 可藉 ByteDance Data SDLC 與自研 AI Agent SDK 的技術底蘊切入 AI Governance 工程架構, 但必須誠實區分"架構設計推演"與"實際監管送審經歷".
- **直接管理幅度上限為 `5` 人 (Change Healthcare)**: ByteDance 的跨業務線採用來自"平台與 Data SDLC 抽象"的無職權影響力 (Influence without Authority), 而非直接匯報線; 投遞 `Senior EM` 或 `Director` 時應誠實揭露, 建議以 `Staff Compliance Platform Engineer` 或 `EM (單一 6-10 人團隊)` 為最佳落地點.

---

## 技能樹總覽 (Skill Tree Diagram)

下圖呈現從 `Junior` 到 `Director` 跨越 `Audit Automation`, `Policy-as-Code`, `Privacy & Data Residency`, `Financial / SOX Controls` 與 `AI Governance` 五大主軸的前置相依路徑與 Staff+ 雙軌分岔 (`Principal IC` vs. `EM -> Director`), 可搭配 [互動式網頁技能樹 (index.html)](index.html) 點擊檢視每個節點的前置條件與解鎖能力:

```mermaid
flowchart TD
    subgraph T1["Tier 1: Junior (L3)"]
        J1["J1: SOC 2 / ISO 27001 & Audit Trails"]
        J2["J2: PII Classification & Data Hygiene"]
    end

    subgraph T2["Tier 2: Mid (L4)"]
        M1["M1: WORM Logs & Automated PBC / UAR"]
        M2["M2: DSR Deletion & Crypto-Shredding"]
        M3["M3: CI/CD Guardrails & Drift Detection"]
    end

    subgraph T3["Tier 3: Senior (L5)"]
        S1["S1: Policy-as-Code (OPA/Rego & Kyverno)"]
        S2["S2: Continuous Control Monitoring (CCM)"]
        S3["S3: Data Residency & Data SDLC"]
        S4["S4: SOX ITGC & AI Compliance Gateway"]
    end

    subgraph T4["Tier 4: Staff (L6 IC)"]
        ST1["ST1: Paved Roads & Compliance SDKs"]
        ST2["ST2: Multi-Framework CCF Engine"]
    end

    subgraph T5["Tier 5: Staff+ Fork (Principal IC vs. EM)"]
        P1["P1 [Principal]: Multi-Jurisdiction & AI Architecture"]
        P2["P2 [Principal]: External Regulator & Big 4 Strategy"]
        EM1["EM1 [EM]: Compliance Engineering Execution"]
    end

    subgraph T6["Tier 6: Director (L8 / D1+)"]
        D1["D1: Org Topology & Compliance-as-Product"]
        D2["D2: Enterprise Risk & Global Market-Entry"]
    end

    J1 --> M1
    J2 --> M1
    J2 --> M2
    J1 --> M3

    M1 --> S1
    M3 --> S1
    M1 --> S2
    M3 --> S2
    M2 --> S3
    M1 --> S4
    M2 --> S4

    S1 --> ST1
    S2 --> ST1
    S2 --> ST2
    S3 --> ST2
    S4 --> ST2

    ST1 --> P1
    ST2 --> P1
    ST2 --> P2
    ST1 --> EM1
    ST2 --> EM1

    P1 --> D1
    EM1 --> D1
    P1 --> D2
    P2 --> D2
    EM1 --> D2
```

---

## 2. 全職涯進階階梯總覽 (Junior -> Director)

### 2.1 職級演化與 Staff+ 雙軌分岔圖

```text
[Junior (L3)] -> [Mid (L4)] -> [Senior (L5)] -> [Staff (L6)]
                                                   |
                        +--------------------------+--------------------------+
                        | (IC 專家軌)                                         | (管理軌)
                        v                                                     v
                [Principal (L7 IC)]                             [Engineering Manager (M1/M2)]
                        |                                                     |
                        |                                             [Senior EM (M3)]
                        v                                                     |
                        +-----------------------> [Director (D1+)] <----------+
```

### 2.2 職級能力矩陣 (Level-by-Level Matrix)

| 職級 | 負責範圍 (Scope of Ownership) | 核心技術與領導力 (Core Competencies) | 關鍵交付物 (Key Deliverables) | 衡量指標 (Success Metrics / KPIs) | 晉升訊號 (Promotion Signals) 與卡關反模式 (Anti-Patterns) |
| --- | --- | --- | --- | --- | --- |
| **Junior**<br>(0-2 年) | 單一明確的合規工單 (Ticket), 例行證據彙整腳本, 單一服務權限盤點與既有控制項維護 | 熟悉 SOC 2 Type II / ISO 27001 / GDPR 基本概念; SQL 與日誌查詢能力; Git/CI-CD 變更流程規範; 基本 IAM Least Privilege 與 PII 標記; 撰寫可重現的 Evidence Script | 自動化截圖/API 證據抓取腳本 (取代純手動貼圖); 單一服務 PII 欄位清冊; User Access Review (UAR) 異常清查修復 PR | 證據準時交付率 (`100%`), 稽核員退件率 (PBC Rework Rate), 個人 PR 合規檢查零違規 | **晉升訊號**: 主動把每月重複手動拉資料的工單寫成腳本, 能說出某條控制項背後防範的真實風險而不只是照單打勾.<br>**反模式**: 用手動截圖應付稽核, 在開發/測試環境直接複製生產 PII 資料, 為了趕進度要求關閉 CI 分支保護或把 Secret 硬編碼. |
| **Mid**<br>(2-4 年) | 端到端負責 1-2 個合規系統或關鍵控制域 (如自動化 UAR, 資料保留 TTL/刪除管線, Git/CI 變更稽核鏈) | WORM 不可變審計日誌 (S3 Object Lock / Hash Chain); PII 自動掃描分類與 TTL / Crypto-Shredding 刪除工作流; IAM RBAC/JIT 提權整合; CI/CD 強制雙人審查與 SAST/SCA 門檻; 基本 SQL 審計報表 | 端到端 Right-to-be-Forgotten (DSR) 自動化刪除管線; 不可變稽核日誌匯流排; CI/CD 合規門禁檢查 (PR Checks); 稽核 PBC 證據 API 化 | DSR SLA 達成率 (如 `<30` 天), 手動合規收集工時下降, 季度 UAR 完成率 (`100%`), 控制項誤報率 | **晉升訊號**: 遇到產品團隊抱怨合規卡關時能設計低摩擦工作流化解; 理解"合規刪除 vs 不可變帳務留存"的技術衝突並實作 Crypto-Shredding 解法.<br>**反模式**: 變成"只會說 No 的工單守門員", 產出大量誤報告警讓業務團隊選擇繞過, 刪除資料時漏掉備份或下游搜尋索引. |
| **Senior**<br>(4-8 年) | 主導跨服務合規子系統與核心技術控制面 (Policy-as-Code 平台, 連續控制監控 CCM, 跨區資料落地, 財務對帳或 AI 脫敏閘道); 指導 Junior/Mid | **OPA/Rego** 與 **Kyverno** 寫作與效能治理; AWS Config / GCP Org Policy; 跨區 Data Residency Routing 與 Pseudonymization; SOX ITGC / 複式記帳對帳控制; LLM PII Scrubbing; 撰寫跨團隊 RFC | 全環境 Policy-as-Code 規則庫 (CI + Admission + Runtime Drift); 24/7 Continuous Control Monitoring (CCM) 儀表板; 跨區換區與資料 SDLC 模組; 外部稽核技術答辯主筆 | 控制項自動化覆蓋率 (`>85%`), Mean Time to Detect Control Drift (`<1h`), 稽核期工程團隊被打斷次數下降, 零重大 Audit Finding (Material Weakness) | **晉升訊號**: 不再等稽核季才救火, 用系統架構消滅一整類審計風險; 能同時用"工程語言"與"稽核/法務語言"無損翻譯需求.<br>**反模式**: 象牙塔式寫出沒人懂的 Rego 規則直接阻斷生產發布, 忽略效能與誤殺代價; 自己包辦所有審計答辯成為團隊單點瓶頸. |
| **Staff**<br>(8-12 年+) | 跨多個事業群或整條產品線的 **Compliance-as-Code / Data Governance / Privacy 平台架構**; 無職權推動跨部門採用 | **Paved Roads (黃金路徑)** 平台抽象設計; 多框架共通控制模型 (CCF: Build Once, Satisfy SOC 2 + ISO + PCI + GDPR); 跨洲際資料主權與 Eventual Compliance Consistency; 大規模資金/AI 決策可重放性 (Replayability); 多年期技術債償還路線圖 | 跨業務線自願採用的 Data SDLC / Compliance SDK; 多年期跨區合規演進藍圖 (從短期搬遷收斂為單一平台); 組織級 Risk Waiver 與補償控制技術標準; AI Governance 技術藍圖 | 跨團隊 Paved Road 採用率, 單次新增法規/市場的工程邊際成本降幅 (如維護人力職等節省), 跨系統合規 P0 事件歸零 | **晉升訊號**: 把"痛苦的合規成本"變成"產品團隊用了反而開發更快的安全護欄"; 懂得在不可談判的法規死線下先做可控短期解, 再靠架構收斂還債.<br>**反模式**: 設計過重且接入成本極高的通用平台導致各隊陽奉陰違; 只追求 100% 理論合規而忽略商業上線窗口. |
| **Principal (IC)**<br>(12 年+) | 全公司級隱私, 監管科技 (RegTech) 與可信 AI 技術願景; 2-3 年跨法域架構賭注與高難度技術談判 | 全公司多雲與多法域資料主權拓撲; Build-vs-Buy 總擁有成本 (TCO) 與 GRC/Privacy 廠商鎖定對策; 外部監管機關/一線銀行/大客戶 CISO 技術信任背書; 併購後合規架構整併; 育成多位 Staff IC | 公司級 Trust & Compliance 架構白皮書; 企業級 Common Controls Framework 引擎; 重大新市場技術准入架構決策; 培養 Staff 級架構師梯隊 | 新國家/新牌照技術就緒前置時間 (Time-to-Market-Readiness), 企業級大單合規卡關率歸零, 整體合規工程維運成本佔比 | **晉升訊號**: 你的架構決策直接決定公司能否合法進入歐盟/新加坡金融/美國醫療市場; 能與外部監管審查員及大客戶技術長在白板前建立信任.<br>**反模式**: 脫離一線產品研發痛點, 推出無法在現有 CI/CD 與資料層落地的理想化規範. |
| **Engineering Manager**<br>(管理軌, 1-2 個團隊 6-15 人) | 管理 1-2 支 GRC Engineering / Privacy Platform / Audit Automation 團隊的交付節奏, 招募, 績效與團隊健康度 | 1-on-1 教練與雙語工程師/安全人才培育; 產能配比 (平台建設 vs 稽核配合 KTLO vs 緊急法規回應); 與 Legal / Security / Product 對齊季度 OKR; 建立不靠救火的可持續值班與稽核週期 | 穩定的季度合規交付與零遲交稽核承諾; 清晰的 GRC Engineer Hiring Bar; 透明的稽核負荷與自動化 ROI 儀表板 | 團隊留任率, 稽核季團隊加班時數下降, 季度合規里程碑準時率, 內部開發者對合規平台 NPS | **晉升訊號**: 讓團隊擺脫"稽核季無限救火循環", 建立產品化思維服務內部開發者, 在不親自寫 Rego/Code 下提升團隊交付深度.<br>**反模式**: 把合規團隊變成外部稽核員的"全職截圖客服中心", 無法擋住 Legal/PM 無止盡的臨時需求. |
| **Director**<br>(多團隊 / 組織級, 25-80+ 人) | 多個工程組別 (如 Privacy Eng + GRC Automation + Security/Trust Platform); 年度預算, 組織拓撲, 外部稽核與高階風險治理 | **Team Topologies** (Platform + Enabling + Stream-aligned 介面設計); 風險承受度與補償控制治理 (與 CISO / General Counsel / CTO 共治 Risk Register); 年度 CAPEX/OPEX 與 SaaS (Drata/OneTrust) vs 自研預算分配; 全球擴張監管准入戰略; Exec Memo 與董事會 Audit Committee 彙報 | 年度合規工程組織設計與 Headcount Plan; 全公司 Multi-Framework 成本與風險儀表板; 外部 Big 4 稽核談判與 Scope 邊界戰略; 併購與新市場準入戰略 | 企業級營收解鎖貢獻 (Enterprise Deal Velocity), 外部稽核成本與工程人天雙降, 零重大監管罰款或公開違規事件, Staff/EM 梯隊健康度 | **晉升訊號**: 能用商業與風險語言向 CEO / CFO / Audit Committee 證明"合規平台是市場准入護城河與營收加速器, 而非純成本中心".<br>**反模式**: 過度官僚化建立審批委員會拖垮全公司研發速度, 或為了省短期預算簽下不負責任的 Risk Acceptance 埋下監管炸彈. |

---

## 3. Staff+ 雙軌分岔設計 (Dual-Track Fork)

當工程師跨越 **Senior (L5)** 後, 在合規工程領域面臨關鍵分岔. **兩條軌道同等級別, 但槓桿點截然不同**:

| 比較維度 | IC 專家軌 (`Staff -> Principal`) | 管理軌 (`EM -> Senior EM -> Director`) |
| --- | --- | --- |
| **核心槓桿點** | 透過 **Paved Roads (預設合規架構)**, Data SDLC 平台, Policy-as-Code 引擎與 Common Controls Mapping 放大全公司工程師的安全與合規產出 | 透過 **組織拓撲 (Privacy / GRC / Audit Automation 分工)**, 與 Legal/CISO 優先級談判, 人才培育與預算分配保護研發效能並通過監管審查 |
| **日常時間分配** | 跨團隊架構/RFC 審查 (35%), 核心控制面與原型驗證 (25%), Legal/Audit/Product 技術對齊 (25%), 指導與面試 (15%) | 1-on-1 與人才發展 (30%), 跨部門 (Legal/CISO/PM/Audit) 優先級與產能對齊 (30%), 招募與績效校準 (20%), 風險與稽核里程碑追蹤 (20%) |
| **權威來源** | 技術深度與跨領域翻譯能力 (能把 GDPR/SOX 條文精準轉為低成本分散式系統設計), 讓業務團隊"用了更省事" | 正式匯報線, 招募與考績決策權, GRC 工具採購與 Headcount 預算權, 與 CISO/GC 共簽 Risk Waiver 的治理職權 |
| **與另一軌的合作 (EM-Staff Partnership)** | Staff/Principal 定義"什麼技術控制能用最低延遲與成本同時滿足 SOC 2 + ISO + GDPR", 不跨線決定組員考績 | EM/Director 定義"誰來承接, 稽核死線與平台投資怎麼配比, 怎麼擋掉無效稽核打擾", 不強行拍板 Rego 或資料表分片實作 |
| **常見轉軌陷阱** | 成為"高階法條翻譯機", 只寫長篇合規 RFC 卻沒做出讓業務團隊願意接入的 SDK/Terraform 模組 | 轉任 EM 後把團隊變成"稽核工單外包中心", 每天追著業務團隊要截圖, 導致優秀工程師因缺乏技術成長離職 |
| **對位 Shuk 現況** | **最高勝率切入點**: ByteDance EU 遷移 -> 全球換區 -> Data SDLC -> 跨 DC 通道收斂的多年期架構演進, 加上 Change Healthcare Secret Manager/KMS/Fortify, 直接對位 **Staff IC** | **可漸進橋接**: 具備 `5` 人 Tech Lead 與 `~100` 場面試經驗; 若轉管理軌宜先擔任 6-10 人 **GRC/Privacy Engineering EM**, 補實完整跨部門預算與考績週期後再往 Director 推進 |

---

## 4. 各職級學習與執行檢核清單 (Execution Checklist)

### Junior (L3): 框架基礎, 不可變證據與變更紀律
- [ ] 釐清五大基礎框架的工程邊界: `SOC 2 Type II` (Trust Services Criteria), `ISO 27001`, `GDPR / PDPA`, `PCI-DSS v4.0`, `HIPAA` ([guide.md §1.1](guide.md#11-合規框架工程視角總覽)).
- [ ] 實作並驗證一次"API 自動化抓證據腳本"(如撈取 GitHub Branch Protection + PR Approver 清單存成 JSON + SHA-256 雜湊), 徹底告別手動截圖 ([guide.md §1.2](guide.md#12-audit-evidence-與不可變審計軌跡)).
- [ ] 針對一個微服務完成資料欄位盤點, 標記 `Public / Internal / Confidential / Restricted PII`, 並確認敏感欄位不進 Application Log ([guide.md §1.3](guide.md#13-pii-分類資料保留與刪除ttl-vs-crypto-shredding)).
- [ ] 熟悉 Git/CI-CD 變更管理四原則: PR 雙人審查 (禁自批), Signed Commits, 受保護分支, 以及 Ticket ID 關聯追溯 ([guide.md §1.4](guide.md#14-iam-存取審查與變更管理控制)).

### Mid (L4): 自動化刪除, 不可變日誌與 IAM 治理
- [ ] 設計並實作完整的 Right-to-be-Forgotten (DSR) 非同步刪除管線, 涵蓋主資料庫, 搜尋索引, 快取與歷史備份處理 ([guide.md §1.3](guide.md#13-pii-分類資料保留與刪除ttl-vs-crypto-shredding)).
- [ ] 實作 **Crypto-Shredding** 原型: 以 per-user/per-tenant DEK (由 KMS KEK 包裹) 加密備份或 Append-Only 日誌中的 PII, 刪除時銷毀 DEK 驗證不可解密 ([guide.md §1.3](guide.md#13-pii-分類資料保留與刪除ttl-vs-crypto-shredding)).
- [ ] 部署具備 WORM 保護 (如 AWS S3 Object Lock Compliance Mode) 與 Hash Chain 防竄改驗證的稽核日誌管線 ([guide.md §1.2](guide.md#12-audit-evidence-與不可變審計軌跡)).
- [ ] 整合自動化 User Access Review (UAR) 與 Just-In-Time (JIT) 臨時提權工作流, 落實生產環境零常駐 Admin 權限與 SoD 衝突偵測 ([guide.md §1.4](guide.md#14-iam-存取審查與變更管理控制)).

### Senior (L5): Policy-as-Code, CCM 與核心領域控制
- [ ] 使用 **OPA/Rego** 與 **Kyverno** 建置三層防線: CI 靜態掃描 (Shift-Left) + K8s Admission Webhook + 雲端 Runtime Drift 偵測 ([guide.md §2.1](guide.md#21-policy-as-codeoparego-kyverno-cloud-org-policy)).
- [ ] 設計 Continuous Control Monitoring (CCM) 架構, 定義 Control Health SLI, Evidence Freshness SLA 與限期 Risk Waiver 自動過期機制 ([guide.md §2.2](guide.md#22-自動化證據與連續控制監控-ccm)).
- [ ] 掌握跨區資料主權設計: Home Region Pinning, 跨區 Pseudonymization Token 與 Eventual Compliance Consistency 權衡 ([guide.md §2.3](guide.md#23-data-residency-與跨區資料治理-data-sdlc)).
- [ ] 針對高風險領域擇一深挖並產出技術設計 RFC: 金融帳務 (SOX ITGC + 複式記帳 + T+0/T+1 對帳) 或 AI 合規 (EU AI Act + Model Card + LLM PII Scrubbing) ([guide.md §2.4-2.5](guide.md#24-金融監管帳務與對帳控制sox-itgc--amlkyc)).

### Staff (L6): Paved Roads, 共通控制與跨組織影響力
- [ ] 設計 **Compliance-as-Code Paved Road**: 把 KMS 加密, PII 標註, WORM 日誌與 PR 變更追溯內建進共用框架/Terraform 模組, 讓團隊"不改習慣就預設合規" ([guide.md §3.1](guide.md#31-compliance-as-code-與-paved-roads-平台策略)).
- [ ] 實作 Common Controls Framework (CCF) 映射矩陣: 證明單一技術控制項如何同時滿足 SOC 2 + ISO 27001 + PCI-DSS + GDPR, 消除重複建置 ([guide.md §3.2](guide.md#32-多框架控制項映射common-controls-framework)).
- [ ] 演練"合規死線 vs 架構債"兩階段交付腳本: 能在強硬監管死線前以短期方案如期交付, 並立下明確的統一通道收斂與還債路線 ([guide.md §5](guide.md#5-過去經驗-grill-me-自我深挖題庫含-resume-錨點)).
- [ ] 完整演練 [guide.md §4](guide.md#4-核心架構與管理面試題庫q1---q15) 與 [§5](guide.md#5-過去經驗-grill-me-自我深挖題庫含-resume-錨點) 的 Senior/Staff 題目, 並明確區分實作履歷與機制推演.

### Principal / EM / Director (L7-D1+): 稽核戰略, 風險治理與組織設計
- [ ] 掌握外部稽核員管理實戰: Scope Boundary 切割 (例如 PCI CDE Isolation), PBC 清單自動化與 Finding 根因閉環談判 ([guide.md §3.3](guide.md#33-外部稽核師與監管機構管理)).
- [ ] 制定結構化 Risk Acceptance & Compensating Controls 治理流程, 能為無法立即修改的遺留系統設計可量化且設有時限的補償控制 ([guide.md §3.4](guide.md#34-風險承擔與補償控制治理)).
- [ ] 建立新市場準入 (Global Market-Entry Readiness) 技術藍圖與 Build-vs-Buy (Drata/OneTrust vs 自研 CCM) TCO 評估框架 ([guide.md §3.5-3.6](guide.md#35-全球擴張市場準入與-org-topology-組織設計)).
- [ ] 設計 30-60 人規模的合規工程組織拓撲 (Privacy Eng / GRC Automation / Audit Platform 與 Stream-aligned 產品團隊的協作邊界), 並能撰寫向 CFO/CTO 報告的 ROI Exec Memo ([guide.md §3.6](guide.md#36-組織拓撲預算與供應商策略)).
