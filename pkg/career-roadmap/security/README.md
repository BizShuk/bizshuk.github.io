# Security Engineering Career Roadmap (Junior -> Director)

以 [Resume.md](../../resume/Resume.md) 為真實能力基線, 建構涵蓋 **AppSec (Application Security)**, **Cloud / InfraSec (Cloud & Infrastructure Security)**, **Detection & Response (SecOps / IR)** 與 **Product Security (ProdSec / AI Security)** 的完整安全工程職涯階梯, 從 Junior 一路延伸至 Staff+ 雙軌 (Principal IC vs. Engineering Manager -> Director).

- [互動式網頁版 (index.html)](index.html)
- [深度技術架構實戰與面試題庫 (guide.md)](guide.md)

---

## 技能樹總覽 (Skill Tree Diagram)

以下技能樹涵蓋 **AppSec**, **Cloud / InfraSec**, **Detection & Response** 與 **Product / AI Security** 四大領域, 展現從 Junior 到 Staff+ 雙軌分岔 (`Principal IC` vs. `EM -> Director`) 的技術與治理相依路徑 (可於 [互動式網頁版 Skill Tree 分頁](index.html) 點擊節點檢視前置條件與解鎖能力):

```mermaid
flowchart TD
  subgraph T1["Tier 1: Junior (L3) - 安全基礎與工具素養"]
    J1["J1: OWASP Top 10 & AuthN/AuthZ"]
    J2["J2: TLS/PKI & Crypto Primitives"]
    J3["J3: SAST/SCA Triage & Container Basics"]
  end

  subgraph T2["Tier 2: Mid-Level (L4) - 服務級安全設計"]
    M1["M1: JWT/Session & BOLA/BFLA Hardening"]
    M2["M2: KMS Envelope Encryption & Rotation"]
    M3["M3: Custom SAST Rules & K8s SecurityContext"]
    M4["M4: Single-Service Threat Model & CI Gates"]
  end

  subgraph T3["Tier 3: Senior (L5) - 零信任, 供應鏈與偵測應變"]
    S1["S1: STRIDE, Attack Trees & Trust Boundaries"]
    S2["S2: Zero Trust mTLS/SPIFFE & Cloud IAM"]
    S3["S3: Supply Chain: SLSA, SBOM & Cosign"]
    S4["S4: AI/LLM Security & Tool-Use Sandboxing"]
    S5["S5: Detection-as-Code & IR Forensics"]
  end

  subgraph T4["Tier 4: Staff (L6 IC) - 跨團隊 Paved Roads"]
    ST1["ST1: Paved Roads: AuthZ, Secret & Data SDLC"]
    ST2["ST2: Enterprise Zero Trust & Ephemeral CI/CD"]
    ST3["ST3: SIEM Telemetry Pipeline & Auto-Containment"]
    ST4["ST4: Enterprise AI Agent & RAG ACL Gateway"]
  end

  subgraph T5["Tier 5: Staff+ Dual-Track Fork (Principal IC vs. EM)"]
    subgraph T5_IC["IC Track: Principal (L7 IC)"]
      P1["P1: 2-3Y Security Architecture & Blast Radius"]
      P2["P2: FAIR Risk Modeling & Build vs Buy"]
    end
    subgraph T5_MGMT["Management Track: EM / Senior EM (L6-L7)"]
      EM1["EM1: Team OS & Interrupt Isolation"]
      EM2["EM2: Security Champions & Cross-Org SLAs"]
    end
  end

  subgraph T6["Tier 6: Director (L8) - 組織拓撲與董事會治理"]
    D1["D1: Org Topology, Vendor Consolidation & Budget"]
    D2["D2: Vulnerability SLA, Red Team ROI & Board Risk"]
  end

  J1 --> M1
  J1 --> M2
  J2 --> M2
  J2 --> M3
  J3 --> M3
  J3 --> M4

  M1 --> S1
  M1 --> S4
  M2 --> S2
  M2 --> S4
  M3 --> S2
  M3 --> S3
  M4 --> S1
  M4 --> S3
  M4 --> S5

  S1 --> ST1
  S1 --> ST4
  S2 --> ST1
  S2 --> ST2
  S3 --> ST2
  S4 --> ST4
  S5 --> ST3

  ST1 --> P1
  ST2 --> P1
  ST4 --> P1
  ST3 --> P2

  ST1 --> EM1
  ST2 --> EM1
  ST3 --> EM2
  ST4 --> EM2

  P1 --> D1
  P2 --> D1
  P2 --> D2
  EM1 --> D1
  EM1 --> D2
  EM2 --> D2
```

---

## 1. 履歷起點與誠實邊界 (Baseline & Honest Boundaries)

從後端平台, 分散式資料層與技術主管經驗轉向或對位 Security Engineering (特別是 Staff AppSec / CloudSec / Product Security Architect / Security EM) 時, 必須精準盤點可遷移資產並劃清真實邊界.

### 1.1 可直接兌現的履歷槓桿 (Direct Leverage from Resume.md)

| 履歷事實 (`Resume.md`) | 對應 Security Engineering 核心價值 | 最適切入軌道 |
| --- | --- | --- |
| Change Healthcare 共用框架 (Spring `Secret Manager` plugin, `EventBus`, `AWS Lambda` 框架) + JWT 退訂簽章 + Jenkins CI `KMS` + `Fortify` SAST 修復 | **Paved Roads (安全預設框架)** 與憑證生命週期管理實戰: 把安全能力封裝進內部 SDK, 讓開發團隊預設合規; 具備 SAST 掃描修復與 JWT 安全設計經驗 | AppSec / Platform Security (Senior -> Staff) |
| ByteDance 錢包資料層 (`~5M QPS` 全球 / `99.99%` SLO / 跨 DC 容錯備援) + 交易一致性與對帳 | **高可用安全架構與可用性工程**: 理解安全控制 (mTLS, WAF, AuthZ) 在數百萬 QPS 下的延遲與可用性代價; 熟悉金融帳務防竄改, 冪等性與異常止損對帳 | ProdSec / FinTech AppSec / CloudSec |
| ByteDance 跨區合規資料遷移與 **Data SDLC** (EU 遷移 -> 全球換區合規最終一致性, 資料駐留與保留週期平台化) | **Privacy Engineering & Data Governance**: 將資料駐留 (Data Residency), 保留期限 (Retention) 與跨區合規從一次性專案抽象為平台級 SDLC 屬性 | Security Architect / Privacy & Data Security |
| TSMC MLOps (`Istio`, `Argo CD` GitOps, `Terraform`, GPU 推理排程, `>90%` 測試覆蓋率) + Shanghai Droi CI/CD (`Jenkins/Docker/K8s/Ansible`) | **DevSecOps, IaC 安全與 Service Mesh**: 具備 GitOps 不可變基礎設施與零信任 mTLS (`Istio`) 落地脈絡, 能將安全政策納入 CI/CD Pipeline | CloudSec / DevSecOps / InfraSec |
| AI Engineer (2026/06 ~ present): 整合多模型供應商 (Gemini, Claude, GPT, Grok, DeepSeek, Qwen) 的 **Agent SDK** 與帳號/支付/雲端自動化 | **AI / LLM Security (前沿增量)**: 實作過多模型統一介面與 Tool-Use 呼叫鏈, 具備第一手設計 Prompt Injection 防護, Tool Sandboxing 與模型資料防外洩的實務語境 | AI Security / ProdSec (Staff+) |
| Change Healthcare `5` 人 Tech Lead + Code Review 標準 + ~`100` 場面試經驗 + 跨團隊框架推廣 | **Security Leadership & Champions**: 擁有帶隊經驗, 跨團隊無匯報線影響力 (靠框架採用而非行政命令) 與人才評估能力 | Staff Security IC / Security EM |

### 1.2 誠實邊界 (Do Not Claim)

嚴格遵守不誇大, 不捏造原則, 在面試與履歷敘事中明確守住以下邊界:

- **不可宣稱曾任專職 SOC Analyst (Tier 1/2/3) 或全職 DFIR Lead**: 過去具備生產事故 On-Call 排障與日誌告警 (CloudWatch/SNS, EFK, Jaeger, DataDog) 經驗, 但並非 24/7 SOC 威脅狩獵或磁碟記憶體數位鑑識專職人員.
- **不可宣稱專職 Red Team / 進階滲透測試專家 (OSCP / Exploit Dev)**: 熟悉常見漏洞成因與修復 (OWASP Top 10, JWT, KMS, Fortify SAST), 但未曾擔任專門的攻防演練紅隊或二進位漏洞挖掘研究員.
- **不可宣稱曾主導過公司級 SOC 2 / ISO 27001 / PCI-DSS 外部稽核簽核或擁有 CISO 級安全預算審批權**: 具備 EU 資料合規遷移與 Data SDLC 執行經驗, 但非專責 GRC 合規簽核官.
- **管理幅度誠實揭露**: 直接匯報管理規模為 `5` 人 (Change Healthcare Tech Lead); ByteDance 的跨團隊影響力來自"平台框架與 Data SDLC 被其他業務線自願採用", 屬於典型的 Staff IC 影響力模型而非大規模人員管理.

---

## 2. 完整職涯階梯矩陣 (Junior -> Director Progression Matrix)

安全工程師的成長不只是"會更多攻擊手法或工具", 而是從**單點修復漏洞**演進到**設計安全預設系統**, 再到**建立組織級風險治理與經濟學決策**.

| 職級 (Level) | 權責範圍 (Scope of Ownership) | 核心技術與領導能力 (Core Competencies) | 關鍵交付物 (Key Deliverables) | 成功指標 / KPIs | 晉升訊號 (Promotion Signals) | 晉升阻礙 / 反模式 (Anti-Patterns) |
| --- | --- | --- | --- | --- | --- | --- |
| **Junior (L3)** | 單一 PR, 單一服務漏洞修復與既有安全工具日常維運 | - OWASP Top 10 & API Security Top 10 基礎原理<br>- AuthN/AuthZ 基礎 (OAuth 2.0/OIDC 流程, Session Cookie 屬性, 基本 RBAC)<br>- TLS/HTTPS, 雜湊 vs 對稱/非對稱加密概念 (絕不自寫加密演算法)<br>- SAST/SCA/DAST 掃描結果初步分類 (Triage)<br>- Linux 權限, Docker non-root 與基礎網路除錯 | - 修復指定 CVE, SAST/SCA 告警的 PR<br>- 單一服務的基本安全單元測試<br>- 安全巡檢清單 (Checklist) 執行紀錄與工單分類 | - 漏洞修復 PR 返工率低<br>- SCA/SAST Mis-triage (誤判漏報) 比例持續下降<br>- 基礎安全工單 SLA 準時完成率 | - 能獨立重現常見漏洞 (如 IDOR/XSS/SQLi) 並解釋根本原因, 而非只複製貼上修補程式碼<br>- 主動提問邊界條件並撰寫回歸測試 | - **工具人陷阱**: 只會把掃描器報表轉貼給開發團隊而不驗證是否誤報 (False Positive)<br>- 盲目升級套件導致服務中斷或破壞功能 |
| **Mid-Level (L4)** | 整個微服務或單一產品模組的安全設計與獨立 Code Review | - 深入掌握 JWT 陷阱 (`alg=none`, 密鑰混淆, `aud`/`iss` 驗證), RBAC vs ABAC, CSRF/SSRF 防護<br>- KMS / HSM 信封加密 (Envelope Encryption) 與輪替實作<br>- 熟練 SAST (Semgrep/CodeQL/Fortify) 客製化規則減少雜訊<br>- 容器與 K8s 安全加固 (`drop ALL`, `readOnlyRootFilesystem`, seccomp, distroless)<br>- 參與小組級 Threat Modeling | - 單一服務 Threat Model 文件<br>- 自訂 SAST/IaC 規則 PR (降低團隊誤報率)<br>- CI/CD Pipeline 安全閘門整合 (SCA/Secret Scanning)<br>- 安全設計審查 (Design Review) 意見書 | - 服務 P0/P1 漏洞 0 上線漏網<br>- SAST 規則誤報率 (FP Rate) < 15%<br>- 開發者安全審查平均週轉時間 (Turnaround) < 2 個工作天 | - 能在設計階段 (寫 code 前) 發現邏輯漏洞 (如 BOLA, 越權狀態機, 競爭條件)<br>- 開始針對重複出現的錯誤撰寫團隊文件或輔助函式 | - **Gatekeeper 心態**: 只說"這不安全不能上線", 卻給不出符合業務需求的可行替代架構<br>- 過度關注低風險理論漏洞, 忽略真實高風險暴露面 |
| **Senior (L5)** | 多個相鄰服務, 整個產品線或單一安全子領域 (AppSec / CloudSec / SecOps) | - 系統級 Threat Modeling (STRIDE, Attack Trees, Trust Boundaries)<br>- 零信任網路與工作負載身分 (`mTLS`, `SPIFFE/SPIRE`, Istio)<br>- 雲端 IAM 最小權限規模化 (AWS Permission Boundaries / SCPs, IRSA, GCP WIF, K8s OPA/Kyverno)<br>- 供應鏈安全基礎 (SBOM, 簽章驗證, OIDC 無長期金鑰 CI/CD)<br>- 偵測工程 (Detection-as-Code: Sigma/YARA/Falco) 與事件應變 (Containment & Forensics)<br>- AI/LLM 基本防護 (Prompt Injection 邊界, Tool-Use 權限隔離) | - 跨服務端到端 Threat Model 與架構圖<br>- 內部安全共用函式庫 / Terraform 安全模組 (初版 Paved Road)<br>- 關鍵高危告警的 Detection Rule 與 IR Runbook<br>- P0/P1 安全事件根因分析 (Post-Mortem) | - 所負責產品線重大安全事件數 = 0<br>- 關鍵高危漏洞 MTTD / MTTR 達標 (e.g. Critical < 24h)<br>- 開發團隊對安全審查的滿意度與採用率 | - 不只修單一漏洞, 能辨識"整類問題"並透過共用元件或 CI Check 根除<br>- 在壓力下的事故應變中冷靜主導圍堵 (Containment), 並產出無指責 Post-Mortem | - **英雄主義**: 靠自己手動救火或一對一盯人修復所有漏洞, 沒有建置可擴展機制<br>- 缺乏商業上下文, 無法根據資料敏感度調整安全要求強度 |
| **Staff (L6)** | 跨團隊 / 跨組織 (50-200+ 工程師) 的關鍵安全平台, Paved Roads 與技術路線圖 | - **Paved Roads 架構師**: 設計開發者無痛採用的 Secure-by-Default 框架 (AuthN/AuthZ SDK, Secret Manager, KMS Wrapper, Data SDLC)<br>- 企業級供應鏈安全 (SLSA L2/L3, Cosign Provenance, Ephemeral Runners)<br>- 規模化偵測與自動化圍堵管線 (SIEM 降噪與成本優化, SOAR 自動處置)<br>- 進階 AI/LLM 安全架構 (Agent 沙盒, RAG ACL 繼承, 機敏資料防外洩管線)<br>- 跨部門技術影響力 (RFC, 架構委員會, 無匯報線推進採用) | - 跨全公司採用的安全平台 / SDK (附遷移指南與降本成效數據)<br>- 全公司級供應鏈 / 零信任 / AI 安全 RFC 與多年期技術藍圖<br>- Security Champions 技術課程與架構審查標準<br>- 跨團隊自動化安全護欄 (Guardrails) | - Paved Road 採納率 (Adoption Rate > 80%)<br>- 整類漏洞發生率下降 (如 Hardcoded Secrets 或 SSRF 趨近於 0)<br>- 安全控制對產品延遲 / 開發速度的負面影響最小化 | - 解決組織級模糊不清的問題 (如"我們如何讓上百個微服務在不拖慢開發的前提下達成最小權限")<br>- 影響力來自"其他團隊自願採用你的框架與標準" | - **象牙塔架構師**: 設計出理論完美但開發者極難使用的安全框架, 導致團隊繞道 (Shadow IT)<br>- 無法量化技術方案對工程成本與交付速度的影響 |
| **Principal (L7 IC)** | 全公司 / 多事業群最高技術架構權威, 定義 2-3 年安全技術護城河與產業級難題 | - 跨領域系統架構統一 (AppSec + CloudSec + SecOps + AI Safety 一體化)<br>- 量化風險模型 (FAIR / Blast Radius 建模) 與極端威脅對抗 (APT / Insider Threat / 跨區域合規衝突)<br>- 技術選型與 Build vs. Buy 終極決策 (評估數百萬美金級供應商方案 vs 自研)<br>- 成為高管與董事會的技術翻譯官: 將複雜技術風險轉譯為商業損失敞口 | - 全公司 2-3 年 Security Architecture 北極星文件<br>- 跨 BU 高風險情境 (如 AI Agent 大規模資料存取或跨國資料主權隔離) 核心架構設計<br>- 業界頂級技術影響力 (CVE, 開源專案, 跨公司技術標準) | - 全公司關鍵資產爆炸半徑 (Blast Radius) 可量化縮減<br>- 重大技術債務系統性清償與架構簡化 (降低全組織維護成本)<br>- 培養出多名 Staff 級安全工程師 | - 在沒有標準答案的領域 (如新型 AI 架構或極端低延遲與零信任衝突) 定出業界領先且可落地的方案<br>- 決策能同時贏得 CTO/CISO 與一線資深工程師的尊重 | - **只說不做 / 脫離一線**: 長期不碰程式碼與真實架構邊界, 淪為只畫 PPT 的顧問<br>- 無法對高層說真話, 或過度追求技術純潔性而忽略商業存續 |
| **EM / Senior EM (L6-L7 Mgmt)** | 1-3 個安全工程團隊 (5-25 人), 負責人員招募, 績效, 交付節奏與跨部門對齊 | - 安全人才招募, 面試標準制定與職涯輔導 (Coaching)<br>- 平衡"救火 (Reactive IR/Triage)"與"平台建設 (Proactive Engineering)"的團隊產能分配<br>- 漏洞 SLA 與例外審批流程的營運管理<br>- 與 Product / Platform EM 談判資源優先級與里程碑 | - 團隊季度/年度 OKR 與人力招聘計畫<br>- 穩定運作的 On-Call 輪值與心理安全文化<br>- Security Champions 跨部門運作機制<br>- 團隊能力矩陣與繼任計畫 (Succession Plan) | - 團隊留任率與健康度 (避免 SecOps Burnout)<br>- 關鍵專案準時交付率 + 季度計畫外打斷比例控制 (< 25%)<br>- 培養與晉升團隊成員 (Senior -> Staff) | - 能把個人技術能力成功轉化為"讓團隊整體產出倍增"的系統與文化<br>- 懂得在業務高壓下保護團隊不做無意義的合規表面工夫, 專注真實風險消減 | - **超級 IC 症候群**: 自己跳下去寫最難的 code 或自己處理所有 P0, 導致團隊成員無法成長<br>- 無法拒絕不合理需求, 讓安全團隊淪為業務團隊的免費雜工 |
| **Director (L8)** | 多個安全職能組織 (30-100+ 人: AppSec, CloudSec, SecOps/IR, ProdSec), 掌握預算, 組織拓撲與高階風險治理 | - **組織拓撲設計**: 決定 AppSec / CloudSec / SecOps / ProdSec 的邊界與 Hub-and-Spoke 協作模式<br>- **安全預算與供應商整併**: TCO 優化, SIEM 資料量成本治理, Red Team / Bug Bounty / Pentest ROI 評估<br>- **風險治理制度**: 企業級 Vulnerability SLA, 風險例外簽核權限表 (Risk Acceptance Matrix), 事故對外與法遵溝通<br>- **董事會與高管匯報**: 用商業風險, 資產覆蓋率, MTTD/MTTR 趨勢爭取資源與影響產品策略 | - 年度全公司安全策略, 組織架構與數百萬美金級預算案<br>- 董事會 / 審計委員會季度安全態勢報告 (Board Deck)<br>- 跨公司安全治理政策 (Vulnerability SLA, AI Acceptable Use & Security Policy)<br>- 供應商整併與自研/採購 (Build vs. Buy) 投資組合 | - 全公司重大安全事故發生率與財務/聲譽損失控制<br>- 皇冠明珠資產 (Crown Jewels) 保護覆蓋率 & Critical SLA 達成率 (> 95%)<br>- 安全總持有成本 (Tooling + Headcount) 佔研發預算比例合理化與 ROI 提升<br>- 培養出能獨當一面的 EM 與 Principal | - 將安全部門從"成本中心 / 阻礙者"轉型為"信任賦能者 (Trust Enabler)", 直接幫助企業贏得大客戶合約與合規市場准入<br>- 在危機 (如重大資料外洩或零日漏洞爆發) 時展現跨法務, 公關, 技術與高層的定海神針領導力 | - **合規劇場 (Compliance Theater)**: 只追求通過稽核拿證書, 卻放任真實高風險路徑裸奔<br>- 買了一堆重疊工具 (Tool Sprawl) 卻沒有整合進工程流程, 導致預算浪費與告警疲勞 |

---

## 3. Staff+ 雙軌分岔設計 (Dual-Track Fork at Senior / Staff+)

在 **Senior (L5)** 之後, 安全工程師會面臨職涯分岔. 兩條路徑在組織中擁有平等的職等地位與影響力, 差別在於**槓桿點 (Leverage)** 的不同:

```text
                        [ Senior Security Engineer (L5) ]
                                        |
              +-------------------------+-------------------------+
              | (技術槓桿: 系統架構 / Paved Roads / 平台)           | (組織槓桿: 團隊系統 / 優先級 / 預算)
              v                                                   v
   [ Staff Security Engineer (L6 IC) ]                [ Security Engineering Manager (L6 Mgmt) ]
   - 跨團隊設計並落地 Paved Roads / Zero Trust          - 帶 5-10 人小隊 (AppSec 或 CloudSec 或 SecOps)
   - 主導全公司 RFC, 複雜威脅模型與 AI 沙盒架構            - 平衡安全營運 (IR/Triage) 與工程建設產能
              |                                                   |
              v                                                   v
   [ Principal Security Engineer (L7 IC) ]            [ Senior Security EM (L7 Mgmt) ]
   - 定義 2-3 年全公司安全技術護城河與 Build vs Buy       - 管理多個子領域團隊 (15-30 人) 與多名 EM/Staff
   - 跨 BU 最高技術仲裁者, 向 CTO/CISO 提供技術風險翻譯    - 運作 Security Champions 網絡與跨部門 SLA 談判
              |                                                   |
              +-------------------------+-------------------------+
                                        |
                                        v
                     [ Director / VP of Security / CISO (L8+) ]
                     - 統一 AppSec + CloudSec + SecOps + ProdSec 組織拓撲
                     - 掌握總體預算, 供應商整併, 風險例外簽核與董事會匯報
```

### 如何選擇適合你的分岔 (對照 Shuk Resume.md)

1. **IC Track (`Staff -> Principal`)**: 如果你最享受寫出優雅的共用框架 (如 `Secret Manager` plugin, `EventBus`, `Data SDLC` 平台抽象), 靠技術深度與可複用系統讓上百名工程師"自然地做對的事", 且不希望每天被 1:1, 績效評估與跨部門政治消耗精力, **Staff Security Architect / Platform Security** 是最直接的發揮場.
2. **Management Track (`EM -> Senior EM -> Director`)**: 如果你希望從 `5` 人 Tech Lead 的經驗出發, 進一步承擔組織拓撲設計, 團隊產能分配 (防範 SecOps 過勞), 招聘培養高階工程師與管理跨部門風險 SLA 談判, 則走 **Security EM -> Director** 路徑. 許多成功的 Director 都在 Staff IC 階段親手建置過至少一個核心安全平台, 因此在管理層具備不可替代的技術判斷力.

---

## 4. 各職級實戰檢核清單 (Level-by-Level Execution Checklist)

以下檢核表與 [互動式網頁版 (index.html)](index.html) 第三分頁同步 (勾選狀態會儲存在瀏覽器 `localStorage`).

### Junior (L3): 安全基礎與工具素養

- [ ] 精熟 OWASP Top 10 與 OWASP API Security Top 10 (能口頭解釋並手寫 PoC 驗證 BOLA/IDOR, SSRF, SQLi, XSS).
- [ ] 掌握 OAuth 2.0 / OIDC (Authorization Code + PKCE), JWT 簽章驗證陷阱 (`alg=none`, RS256/HS256 混淆) 與 Cookie 安全旗標 (`HttpOnly`, `Secure`, `SameSite`).
- [ ] 理解加密 primitives 使用邊界: 對稱 AEAD (`AES-256-GCM`), 密碼雜湊 (`Argon2id` / `bcrypt`), KMS 信封加密概念, 絕不自研加密演算法.
- [ ] 能獨立執行 SAST / SCA / DAST 告警分類 (Triage), 區分真實可達漏洞 (Reachable) 與誤報 (False Positive), 並為開發者寫出可執行的修復 PR.
- [ ] 完成 Linux 與容器基礎加固實作: Dockerfile 非 root 執行, 精簡基底映像 (Distroless), K8s `runAsNonRoot` 與 `drop: ["ALL"]`.

### Mid-Level (L4): 服務級安全設計與審查

- [ ] 主導至少 2 個微服務或產品模組的 Threat Modeling (資料流圖 + 信任邊界 + STRIDE 分析) 並產出具體緩解措施.
- [ ] 實作並審查 RBAC / ABAC 授權模型, 確保物件層級授權 (Object-Level AuthZ) 在每次請求都有強制校驗.
- [ ] 撰寫客製化 SAST 規則 (如 Semgrep / CodeQL) 或 CI/CD 安全閘門 (Secret Scanning + SCA阻斷規則), 將團隊誤報率壓低至可控範圍.
- [ ] 設計並實作雲端密碼輪替與 KMS 信封加密流程 (如 AWS KMS + Secrets Manager 動態憑證, 消除靜態長效金鑰).

### Senior (L5): 系統級架構, 雲端零信任與偵測應變

- [ ] 在生產環境設計或審計零信任架構: 服務間嚴格 mTLS (SPIFFE/SPIRE 或 Istio `STRICT` mTLS) 與工作負載身分聯邦 (AWS IRSA / GCP WIF).
- [ ] 設計雲端多帳號 / 多叢集最小權限護欄: AWS SCP / Permission Boundaries + K8s Admission Control (OPA Gatekeeper / Kyverno).
- [ ] 建立供應鏈安全管線: 產出 CycloneDX/SPDX SBOM, 使用 Sigstore/Cosign 簽署容器映像與驗證 Provenance (SLSA Level 2+), CI/CD Runner 改用短效 OIDC Token.
- [ ] 編寫 Detection-as-Code 規則 (Sigma / Falco eBPF / YARA) 並主導一次完整的事件應變演練 (Containment -> Eradication -> Timeline Forensics -> Blameless Post-Mortem).
- [ ] 針對 AI/LLM 應用設計端到端威脅防禦: 間接 Prompt Injection 防護, Tool-Use 最小權限沙盒, RAG 權限繼承與敏感資料外洩 (DLP) 過濾.

### Staff (L6): 跨團隊 Paved Roads 與組織級技術推進

- [ ] 設計並推動至少一項全組織採用的 **Paved Road (Secure-by-Default 框架)** (如統一 AuthZ 中介層, Secret Manager 插件, 安全資料存取層), 讓採用率超越單純人工宣導.
- [ ] 主導一份跨多團隊的重大安全 RFC (如全公司服務 Zero Trust 遷移, Global Data SDLC 治理或 AI Agent 沙盒標準), 並完成從原型到大規模遷移的落地.
- [ ] 建立或技術主導 Security Champions 計畫的培訓與審查標準, 將單一安全團隊的審查瓶頸轉化為各產品線的內建能力.
- [ ] 優化偵測與安全掃描架構的訊噪比與成本: 消除 SIEM 無效高基數日誌, 將關鍵告警精準度提升至可執行自動化圍堵的水準.

### Principal / EM (L7): 多年期架構策略或團隊系統建設

- [ ] `[Principal IC]` 撰寫全公司 2-3 年 Security Architecture 北極星藍圖, 明確定義皇冠明珠資產的爆炸半徑 (Blast Radius) 上限與技術消減路徑.
- [ ] `[Principal IC]` 主持重大安全架構的 Build vs. Buy 評估 (結合系統整合複雜度, 維護人力與數年 TCO 數據), 說服高管層與工程領袖達成共識.
- [ ] `[EM / Senior EM]` 建立並營運健康的團隊節奏: 明確切分 Reactive (On-Call/IR/Triage) 與 Proactive (Paved Roads/平台工程) 產能比例, 確保工程師職涯成長與低倦怠率.
- [ ] `[EM / Senior EM]` 與 Product / Infra 部門領袖建立漏洞 SLA 與風險例外談判機制, 讓安全要求直接融入季度研發排程 (OKR / Roadmap) 而非臨時插隊.

### Director (L8): 組織拓撲, 預算投資組合與董事會治理

- [ ] 設計並動態調整多團隊安全組織拓撲 (AppSec, CloudSec, SecOps/IR, ProdSec 的職責切分與 Hub-and-Spoke 協作介面).
- [ ] 制定企業級 Vulnerability SLA 與風險例外治理矩陣 (Risk Exception Matrix): 結合 EPSS/KEV/可達性定義修補期限與 VP/CISO 風險承擔簽核流.
- [ ] 執行安全供應商整併與年度預算規劃: 量化評估 Red Team, Bug Bounty, Pentest 與商業工具的真實投資報酬率 (ROI), 削減重疊工具支出.
- [ ] 建立董事會與高管層安全儀表板: 以商業風險語言匯報 MTTD, MTTR, Paved Road 覆蓋率, 關鍵 SLA 達標率與爆炸半徑縮減成果.

---

## 5. 延伸閱讀與實戰對照

- 若你正在準備系統設計, 技術深度補強或安全架構面試, 請直接閱讀 [guide.md](guide.md):
  - 含 3 組具體 **Vulnerable vs. Secure** 程式碼/組態實戰對照 (JWT & Session 驗證, K8s/Istio 零信任加固, Paved Road KMS 信封加密 & AI Tool-Use 沙盒).
  - 含 **14 題分級技術架構面試題庫** (Junior -> Director 全覆蓋, 附標準答案與面試官評分標準) 與 **6 題 Resume.md 錨點 Grill-Me 深挖題**.
- 若需要快速篩選職級能力矩陣, 複製程式碼或追蹤學習進度, 請使用 [互動式網頁版 (index.html)](index.html).
