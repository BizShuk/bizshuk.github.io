# Infra Engineer Career Roadmap (Junior -> Director)

本路線圖涵蓋 **Infrastructure / Platform / Cloud / SRE** 工程師從 **Junior -> Mid -> Senior -> Staff -> Principal / Engineering Manager -> Director** 的完整職涯進階模型, 並以 [Resume.md](../../resume/Resume.md) 為事實基準校準個人起點與誠實邊界.

- [互動式網頁版 (index.html)](index.html)
- [深度技術架構與 Grill-Me 實戰指南 (guide.md)](guide.md)

---

## 1. 履歷起點與誠實邊界 (Baseline & Honest Boundaries)

本節嚴格對照 [Resume.md](../../resume/Resume.md), 區分"已驗證的生產履歷"與"高階管理/硬體邊界".

### 1.1 可直接兌現的優勢 (Direct Leverage from Resume.md)

| 履歷事實 | 對應 Infra / Platform / SRE 價值 | 對位職級區間 |
| --- | --- | --- |
| ByteDance 錢包資料層 (~`5M QPS` 全球 / ~`2M QPS` 單 DC / `99.99%` SLO / `2x` 單 DC 壓測 / 資源受限僅擴 `50%` 容量) | 大規模分散式容量規劃, 多資料中心備援 (Cross-DC Redundancy), 熱點分片與高可用 SLO 治理解構 | Senior -> Staff IC |
| ByteDance 跨區合規遷移與 Data SDLC 平台化 (收斂一次性搬遷通道, 降低 2 個職等維護成本) | 把"一次性專案"抽象為"跨業務線平台屬性", 具備 Staff 級跨團隊架構影響力 | Staff IC / Principal 預備 |
| TSMC MLOps GPU 排程器 + GitOps (`Argo CD`, `Terraform`, `K8s`, `Istio`, `Prometheus`, `Grafana`, `EFK`) | 算力排程 (Distributed Compute), IaC/GitOps 落地, 可觀測性基礎與專案治理標準 (`>90%` 覆蓋率) | Senior Infra / Platform |
| Change Healthcare Tech Lead (帶 `5` 人, 主導 `~100` 場面試評核, 自研 `EventBus` / `Secret Manager` / `AWS Lambda` 共用框架) | Internal Developer Platform (IDP) 共用抽象, 團隊招聘與 Code Review 標準建立, 基礎工程管理實戰 | Staff IC / EM |
| 上海卓易 Cloud Engineer (`Nginx`, `Docker`, `Jenkins`, `Terraform`, `Ansible`, `K8s`, `Linux`, `Lua/Bash`) | 早期即具備從 Linux, 自動化配置到容器化 CI/CD 平台的端到端落地基礎 | Junior -> Mid -> Senior 全棧覆蓋 |
| 自驅 AI Engineer 時期 (`2026/06 ~ present`: 多模型 Agent SDK 與個人帳號/金流/雲端基礎設施編排) | AI-Native 運維自動化, 多雲與自建服務治理實作能力 | Platform / AI Infra 加分項 |

### 1.2 誠實邊界 (Honest Boundaries - Do Not Claim)

- **管理幅度與預算所有權**: 正式匯報線管理經驗為 `5` 人 (Change Healthcare Tech Lead). ByteDance 的跨團隊影響力來自"平台框架與 Data SDLC 採用"而非行政職權; **多團隊組織拓撲重組 (Org Topology)** 與 **CAPEX/OPEX 財務損益 (P&L)** 屬於 Senior EM / Director 階段待累積領域, 面試不可誇大.
- **Linux 核心開發與實體機房網路硬體**: 具備生產級 Linux 排障, 容器網路與雲端架構經驗 (AWS SAA, K8s/Istio), 但**並非** Linux Kernel 程式碼貢獻者, DPDK/eBPF C 語言核心開發者或實體 BGP/EVPN 交換器硬體網路工程師.
- **純 FinOps 財務總監經驗**: 過去在資源受限下以"僅擴充 50% 容量承載 2x 流量"展現技術型成本控制, 但尚未主導過千萬美金級別的多雲年度合約談判 (EDP/PPA) 與全公司 FinOps 記帳分攤 (Chargeback) 制度.

---

## 技能樹總覽 (Skill Tree Diagram)

下圖呈現從 `Junior` 到 `Director` 的前置依賴路徑與 Staff+ 雙軌分岔 (`Principal IC` vs. `EM -> Director`), 可搭配 [互動式網頁技能樹 (index.html)](index.html) 點擊檢視每個節點的前置條件與解鎖能力:

```mermaid
flowchart TD
    subgraph T1["Tier 1: Junior (L3)"]
        J1["J1: Linux Internals & CLI"]
        J2["J2: TCP/IP, DNS & TLS"]
        J3["J3: Docker, CI/CD & IaC Basics"]
    end

    subgraph T2["Tier 2: Mid (L4)"]
        M1["M1: cgroups v2, OOM & Kernel Tuning"]
        M2["M2: K8s Core & Terraform Modules"]
        M3["M3: Symptom Alerting & On-Call"]
    end

    subgraph T3["Tier 3: Senior (L5)"]
        S1["S1: K8s Control Plane & eBPF"]
        S2["S2: Distributed Storage & DR"]
        S3["S3: OTel, Burn-Rate SLO & 2x Load"]
    end

    subgraph T4["Tier 4: Staff (L6)"]
        ST1["ST1: IDP Golden Paths & Self-Service"]
        ST2["ST2: Multi-Region Cell & Data SDLC"]
        ST3["ST3: Chaos Engineering & PRR"]
    end

    subgraph T5["Tier 5: Staff+ Fork (Principal IC vs. EM)"]
        P1["P1 [Principal]: FinOps & Unit Economics"]
        P2["P2 [Principal]: 3-Year TCO & Org Architecture"]
        EM1["EM1 [EM]: People, Hiring & On-Call Health"]
    end

    subgraph T6["Tier 6: Director (L8)"]
        D1["D1: Org Topology & Platform-as-Product"]
        D2["D2: CAPEX/OPEX & Reliability Governance"]
    end

    J1 --> M1
    J2 --> M1
    J2 --> M2
    J3 --> M2
    J1 --> M3
    J3 --> M3

    M1 --> S1
    M2 --> S1
    M1 --> S2
    M2 --> S2
    M2 --> S3
    M3 --> S3

    S1 --> ST1
    S3 --> ST1
    S1 --> ST2
    S2 --> ST2
    S2 --> ST3
    S3 --> ST3

    ST1 --> P1
    ST2 --> P1
    ST2 --> P2
    ST3 --> P2
    ST1 --> EM1
    ST3 --> EM1

    P2 --> D1
    EM1 --> D1
    P1 --> D2
    P2 --> D2
    EM1 --> D2
```

---

## 2. 全職涯進階階梯總覽 (Junior -> Director)

```text
[Junior] -> [Mid] -> [Senior] -> [Staff] ─┬─> [Principal IC] (技術策略 / 跨組織架構 / 技術標準)
                                          └─> [EM -> Senior EM] -> [Director] (組織設計 / 預算 / 業務對齊)
```

- **Junior (L3 / E3)**: 執行確定範圍的任務, 掌握 Linux, 網路, 容器與 CI/CD 基礎, 在明確 Runbook 下處理日常告警與基礎自動化.
- **Mid (L4 / E4)**: 獨立負責單一模組或服務的基礎設施交付, 能透過 Terraform / K8s / 監控儀表板獨立除錯並改善重複人工維運 (Toil).
- **Senior (L5 / E5)**: 負責整個子系統或跨服務平台模組的可靠性, 效能與架構演進; 主導重大事件根因分析與容量規劃, 開始指導初階工程師.
- **Staff (L6 / E6)**: 跨團隊技術定調者 (Force Multiplier), 設計組織級 Golden Paths / IDP 與跨區高可用架構, 透過 RFC 解決模糊且高風險的系統性問題.
- **Principal / EM (L7 / M1-M2)**: 分岔點. Principal 定義多年期全公司技術藍圖, Build-vs-Buy 決策與業界級標準; EM 負責團隊產出, 招聘定級, On-call 健康度與工程師職涯成長.
- **Director (L8 / D1+)**: 負責多組別組織拓撲 (Platform / SRE / Core Infra 切分), 年度 CAPEX/OPEX 預算, 可靠性與業務速度的戰略平衡, 並向 VP / CTO / CFO 彙報商業投資報酬.

---

## 3. 職級能力矩陣 (Level-by-Level Matrix)

### 3.1 Junior Infra / SRE / Cloud Engineer

| 構面 | 具體要求與標準 |
| --- | --- |
| **權責範圍 (Scope of Ownership)** | 單一明確工單, 環境設定微調, 現有 Terraform / Helm 模組維護, 依既有 Runbook 值班二線或影子輪值 (Shadow On-call). |
| **核心技術與領導力** | Linux 基礎 (`ps`, `top`, `df`, `lsof`, `journalctl`, 權限與行程), TCP/IP 與 DNS/HTTP/TLS 排錯, Docker 建置與除錯, Git 與 CI/CD 流水線, Terraform 基礎語法與狀態概念, 撰寫清晰 PR 與故障紀錄. |
| **關鍵產出 (Key Deliverables)** | 可重現的 Dockerfile, 修正告警誤報或補齊單一服務 Runbook, 透過 IaC 新增測試環境資源, 自動化手動腳本 (Bash/Python/Go). |
| **衡量指標 (Success Metrics / KPIs)** | 工單交付準時率, PR 返工率逐月下降, 值班處理遵從 Runbook 無人為擴大事故 (Zero Self-Inflicted Sev1). |
| **晉升訊號 (Promotion Signals)** | 不只照步驟貼指令, 而是能解釋"為什麼會發生"並主動更新過時文件; 開始能在無人手把手指導下修復非典型環境異常. |
| **卡關反模式 (Anti-Patterns)** | 直接進生產主機手動 `kubectl edit` 或改設定卻不回寫 Git/Terraform; 遇到超時只會重啟 Pod 不看日誌與指標; 盲目複製貼上網路 YAML 導致安全暴露. |

### 3.2 Mid-Level Infra / Platform / Cloud Engineer

| 構面 | 具體要求與標準 |
| --- | --- |
| **權責範圍 (Scope of Ownership)** | 端到端負責 1-2 個服務或基礎設施元件的部署架構, IaC 模組化, 監控告警設計與日常 On-call 主輪值 (Primary On-call). |
| **核心技術與領導力** | Linux 資源隔離 (`cgroups v2`, OOM Killer, `TIME_WAIT`, `fd` 限制), Kubernetes 實戰 (Deployment/StatefulSet/Ingress/HPA/RBAC), Terraform 模組封裝與遠端狀態鎖定, Prometheus/Grafana/Loki 基本查詢與告警規則, 獨立撰寫無指責事後檢討 (Blameless Postmortem). |
| **關鍵產出 (Key Deliverables)** | 標準化服務上線模板 (Helm/Terraform), 整合 CI/CD 自動測試與安全掃描, 消滅團隊每週 >4 小時的重複性 Toil, 建置服務專屬 RED/USE 儀表板. |
| **衡量指標 (Success Metrics / KPIs)** | 負責元件的部署成功率 (`>99%`), MTTR (平均修復時間) 縮短, 手動操作工單減少量, Postmortem Action Items 如期關閉率. |
| **晉升訊號 (Promotion Signals)** | 遇到跨層問題 (如應用變慢究竟是 DB 鎖, CNI 還是 CPU Throttling) 能提出假設並用數據驗證; 開始 Review Junior 的 PR 並分享除錯知識. |
| **卡關反模式 (Anti-Patterns)** | 過度告警 (Alert Fatigue), 把每個 CPU > 70% 都設成 Pager 叫醒人; 只會用"加機器/放大規格"掩蓋記憶體洩漏或慢查詢; 對需求來者不拒而不做優先級排序. |

### 3.3 Senior Infra / Platform / SRE Engineer

| 構面 | 具體要求與標準 |
| --- | --- |
| **權責範圍 (Scope of Ownership)** | 主導整個業務線平台, K8s 叢集核心元件, 分散式資料層基礎設施或可觀測性體系; 負責模糊問題的技術拆解並帶領 2-5 人協作落地. |
| **核心技術與領導力** | K8s Control Plane (`etcd` 調優, API server 限流, CNI/Cilium eBPF, Service Mesh), 分散式儲存與資料庫高可用 (主從複製, 分片熱點治理, PITR 與 DR 演練), OpenTelemetry 與 Multi-Window Burn-Rate SLO, 容量規劃與壓測 (2x 流量), 撰寫高品質 RFC 與主持跨團隊技術設計評審. |
| **關鍵產出 (Key Deliverables)** | 零停機時間的叢集升級或資料庫遷移方案, 全鏈路 SLO 與錯誤預算告警架構, 混沌工程演練報告 (含 Blast Radius 控制), 高影響力的共用 SDK/平台模組. |
| **衡量指標 (Success Metrics / KPIs)** | 服務群 SLO 達成率 (如 `99.95%-99.99%`), 重大事故復發率趨近於零, P99 延遲與資源使用效率提升, 被輔導工程師的獨立產出速度. |
| **晉升訊號 (Promotion Signals)** | 主動預見未來 6-12 個月的擴展瓶頸並在事故發生前解決; 在跨團隊衝突中用數據與權衡 (Trade-off) 達成共識; 寫出的架構被其他團隊主動複用. |
| **卡關反模式 (Anti-Patterns)** | "英雄主義"包辦所有救火卻不建立系統性防呆; 追求履歷驅動開發 (Resume-Driven Development), 把簡單架構強塞複雜 Service Mesh/Kafka; 技術設計忽略成本與維運負擔. |

### 3.4 Staff Infra / Platform / SRE Engineer

| 構面 | 具體要求與標準 |
| --- | --- |
| **權責範圍 (Scope of Ownership)** | 跨多個團隊或整個工程部門 (30-150 人) 的技術方向與底層抽象; 解決高不確定性, 跨領域或涉及全公司合規/成本/容災的系統性難題. |
| **核心技術與領導力** | Internal Developer Platform (IDP) Golden Paths 設計 (提升開發者體驗而非製造行政門檻), 多區域雙活與單元化架構 (Cell-based Architecture), 跨系統擴展性與故障隔離模型, 技術債還債節奏規劃, 向上與產品/高層對齊技術投資價值, 向下培養 Senior 工程師成為新 Tech Lead. |
| **關鍵產出 (Key Deliverables)** | 公司級平台抽象 (如統一資料 SDLC, 跨 DC 備援骨幹, 統一身份/秘密/觀測標準), 年度技術戰略 RFC, 全公司 Production Readiness Review (PRR) 機制. |
| **衡量指標 (Success Metrics / KPIs)** | 平台 Golden Path 自然採用率 (Organic Adoption > 80%), 全公司 DORA 指標改善 (部署頻率與變更失敗率), 跨團隊開發與維運人力節省 (例如降低 N 個職等維護成本). |
| **晉升訊號 (Promotion Signals)** | 透過"賦能與抽象"放大整個組織的槓桿, 而非靠自己寫最多程式碼; 能將模糊的商業/合規危機轉譯為可執行的多年期平台資產. |
| **卡關反模式 (Anti-Patterns)** | 象牙塔架構師 (Ivory Tower Architect): 畫出完美架構圖但脫離一線痛點, 最後靠行政命令強迫採用; 只發起大型重寫卻無漸進式遷移路徑導致爛尾; 迴避艱難的跨部門利益協調. |

### 3.5 Staff+ 分岔軌道: Principal IC vs. Engineering Manager (EM)

到達 Staff 後, 職涯出現明確分岔 (註: 兩條軌道皆需極強的系統思維與商業敏感度, 但日常時間分配與核心槓桿截然不同):

| 比較維度 | Principal Infra / Platform Engineer (IC 軌道) | Engineering Manager / Senior EM (管理軌道) |
| --- | --- | --- |
| **核心槓桿** | 技術架構槓桿: 一份關鍵決策改變全公司 3-5 年的技術債與單元經濟成本. | 組織與人才槓桿: 透過招聘, 教練, 權責切分與心理安全感讓 8-30 人穩定產出高價值結果. |
| **主要責任** | 跨公司級技術藍圖, Build vs Buy vs Managed 最終裁決, 極端複雜事故的最後技術防線, 定義工程文化與評審標準. | 1-on-1 職涯發展, 績效校準與晉升推薦, On-call 疲勞治理與人力配比, 與 Product/業務線對齊 Roadmap 與排期承諾. |
| **關鍵產出** | 多年期資料中心/雲端演進戰略, 公司級 FinOps 與可靠性技術規範, 突破性的核心架構設計. | 高留存率與多元梯隊的工程團隊, 可預測的交付節奏, 清晰的團隊邊界與健康的 Value-to-Toil 比例 (`Toil < 30%`). |
| **衡量指標** | 單位交易基礎設施成本 (Cost per QPS/Tx) 下降, 全公司系統性停機時間縮減, 跨組織技術整合度. | 團隊滿意度與留存率, 關鍵人才梯隊繼任深度 (Bench Strength), 專案如期交付率與 On-call 頁面量/人下降. |
| **晉升訊號** | 被 CTO/VP 視為不可替代的技術戰略夥伴, 能預判產業技術演進對公司商業模式的影響. | 培養出能獨立運作的 Tech Lead 與下任 EM, 能同時駕馭多個相關團隊並化解跨部門資源零和博弈. |
| **卡關反模式** | 淪為只寫評論的架構警察 (Reviewer without skin in the game), 或過度沉浸單一技術細節忽略商業時機. | 微觀管理 (Micromanagement) 搶著寫程式或做技術拍板; 無法給出直接且建設性的低績效回饋; 把團隊變成被動接單的救火隊. |

### 3.6 Director of Infrastructure / Platform / SRE

| 構面 | 具體要求與標準 |
| --- | --- |
| **權責範圍 (Scope of Ownership)** | 管理 3-8 個團隊 (約 30-100+ 人), 通常涵蓋 Core Infra, Cloud/Platform Engineering 與 SRE; 擁有部門級年度預算與技術組織設計權. |
| **核心技術與領導力** | **組織拓撲設計 (Org Topology)**: 決定平台團隊, 嵌入式 SRE 與核心基建的切分與互動模式 (參考 Team Topologies); **FinOps 與 CAPEX/OPEX 財務治理**: 雲端長期合約談判, 自建機房折舊與上雲/下雲 ROI 模型; **風險與合規治理**: 資料主權, SOC2/ISO27001/PCI-DSS, 災難復原 (DR) 審計; **高層溝通**: 用"營收風險, 毛利率與研發產出速度"向 CEO/CFO/VP 闡述基建投資. |
| **關鍵產出 (Key Deliverables)** | 年度 Infra 組織規劃與招聘計畫 (Headcount Plan), 全公司級 DORA 與可靠性戰略目標 (如年度 Error Budget 政策), 多年期機房/多雲遷移商業案例 (Business Case). |
| **衡量指標 (Success Metrics / KPIs)** | Infra 成本佔公司營收比 (Infra Cost % of Revenue) 持續優化, 重大事故對營收的年度損失低於風險胃納量, 跨部門研發交付速度提升, EM 梯隊穩定度. |
| **晉升訊號 (VP / CTO 門檻)** | 能直接參與公司級商業策略制定, 用技術平台創造競爭壁壘或顯著毛利優勢, 並建立可自我演進的工程組織文化. |
| **卡關反模式 (Anti-Patterns)** | 失控的組織膨脹 (Empire Building) 導致成本激增但開發者體驗反而變差; 在業務與可靠性之間只會說"不行"而提不出分級降級與商業對價方案; 對底層技術變化完全脫節而被供應商或內部團隊牽著走. |

---

## 4. 各職級學習與執行檢核清單 (Execution Checklist)

### Junior 檢核清單 (打底核心基本功)
- [ ] 能不依賴 Google 順暢使用 `ss`, `lsof`, `iostat`, `vmstat`, `strace`, `journalctl` 定位常見 CPU/Memory/FD/Socket 問題
- [ ] 完整追蹤一次 HTTP/HTTPS 請求從 DNS 解析, `TCP 3-way handshake`, `TLS 1.3` 握手到後端回應的全鏈路封包 (`tcpdump` / `curl -v`)
- [ ] 獨立撰寫一個多階段建置 (Multi-stage), 非 root 使用者且通過安全掃描的 Docker Image 並在 CI/CD 自動推送
- [ ] 使用 Terraform 建立一套包含網路, 計算與託管資料庫的隔離環境 (含 Remote State 與 Lock), 並能為現有服務補寫合格 Runbook

### Mid 檢核清單 (獨立負責服務與消滅 Toil)
- [ ] 解釋並模擬處理過 `cgroups v2` 下的容器 CPU Throttling 與 `OOMKilled` (區分容器層限額與宿主人核心 OOM)
- [ ] 獨立設計一套可複用的 Terraform Module + Helm Chart (含 Liveness/Readiness Probe, HPA 與資源請求/限制設定)
- [ ] 導入基於 Symptom-based 的 Prometheus 告警與 Grafana RED/USE 儀表板, 並實際處理 3 次以上高壓 On-call 且產出 Blameless Postmortem
- [ ] 寫出至少一個將重複人工維運 (Toil) 自動化的工具或 GitOps 流水線, 量化節省每週工時

### Senior 檢核清單 (掌控規模, 儲存與可靠性工程)
- [ ] 掌握 Kubernetes Control Plane (`etcd` Raft 與壓縮, API Server 限流, CNI `iptables` vs `eBPF` Cilium 封包路徑差異)
- [ ] 設計並壓測一個具備熱點隔離, 讀寫分離與 `RPO/RTO` 明確指標的分散式資料庫與快取架構, 並實際完成故障轉移 (Failover) 演練
- [ ] 建立 OpenTelemetry 全鏈路追蹤與 Multi-Window Multi-Burn-Rate SLO 告警體系, 同時解決 Prometheus 高基數 (High Cardinality) 爆炸問題
- [ ] 主導至少 2 份跨團隊架構 RFC (含替代方案權衡與回滾計畫), 並完成容量規劃模型 (如 2x 峰值流量壓測與瓶頸驗證)

### Staff 檢核清單 (平台抽象與跨團隊影響力)
- [ ] 設計並推動一個 Internal Developer Platform (IDP) Golden Path (例如自服務 CI/CD + GitOps + 預建可觀測性), 量測到跨團隊自然採用率與部署前置時間縮短
- [ ] 規劃 Multi-Region Active-Active 或 Cell-based 故障隔離架構, 明確定義跨區一致性邊界與合規資料生命週期 (Data SDLC)
- [ ] 主導混沌工程 (Chaos Engineering) 常態化與 Production Readiness Review (PRR) 門檻制度, 將可靠性前移至上線前
- [ ] 建立技術債量化還債機制 (如將多條一次性資料通道收斂為單一平台骨幹, 顯著降低維護職等與成本)

### Principal / EM 檢核清單 (策略裁決或人才組織引擎)
- [ ] **[雙軌共通]** 主導一次大型 Build vs. Buy vs. Managed 技術經濟評估 (含 3 年 TCO, 人才招募難度與供應商鎖定退場成本)
- [ ] **[Principal IC]** 制定公司級單位經濟指標 (Cost per QPS / Cost per GPU-hour) 與 FinOps 技術優化藍圖, 在不損害 SLO 下實現雙位數百分比成本下降
- [ ] **[Principal IC]** 解決一項跨越 3 個以上部門且涉及合規, 安全或核心架構的多年期技術轉型難題
- [ ] **[EM]** 建立完整的團隊 On-call 健康度指標 (每輪輪值夜間呼叫次數, Toil 佔比 `<30%`), 並培養出至少 1-2 位可獨立帶專案的 Senior / Tech Lead

### Director 檢核清單 (組織拓撲, 預算與高層治理)
- [ ] 設計並落地跨團隊基礎設施組織拓撲 (Platform Team vs. Embedded/Stream-aligned SRE vs. Core Infra 職責邊界與 SLA 契約)
- [ ] 編製並向高層防守年度 CAPEX/OPEX 基礎設施預算, 能將雲端支出直接對應到產品毛利率與 DORA 開發者速度指標
- [ ] 建立全公司 Error Budget 治理政策與重大事故指揮官 (ICS) 演練體系, 讓"停機風險"與"功能發佈速度"具備客觀談判機制
- [ ] 制定 2-3 年機房擴張 / 多雲遷移 / AI 算力基礎設施戰略路線圖, 並建立跨職級招聘定級與績效校準標準
