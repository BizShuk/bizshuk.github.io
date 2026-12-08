# Game Engineer Career Roadmap (Junior -> Director)

本路線圖以業界標準的遊戲工程組織架構為基準, 系統化拆解 **Game Engineer (Client / Gameplay / Engine & Graphics / Multiplayer Server & LiveOps)** 從 `Junior` 到 `Director` 的完整職涯階梯, 能力矩陣, 晉升檢核標準, 雙軌分流設計與實戰執行清單. 同時誠實對位 [Resume.md](../../resume/Resume.md) 的既有資產與能力邊界.

- [互動式網頁版 (index.html)](index.html)
- [深度技術架構與 Grill-Me 實戰指南 (guide.md)](guide.md)

---

## 1. 履歷起點與誠實邊界 (Baseline & Honest Boundaries)

> 定位說明: 本份文件是一套"業界標準的 Junior-to-Director 遊戲工程職涯藍圖". 下方則誠實盤點 [Resume.md](../../resume/Resume.md) 與遊戲工程各職能 (尤其 Multiplayer Server / LiveOps / Platform) 之間可直接遷移的基礎設施能力, 以及不可誇大的領域邊界.

### 1.1 可直接遷移的經驗資產 (Transferable Leverage from Resume.md)

| 履歷事實 | 對應遊戲工程價值 | 適用子領域 |
| --- | --- | --- |
| Gamesofa Inc. (2012/11 ~ 2015/04, Game & BI Developer): 麻將/撲克/FPS/RPG 遊戲公司, 開發"神來也大老二""神來也德州撲克"Win8 版, Omaha 牌型演算法時間複雜度優化, 好友/問卷系統與數據分析管線 | 理解遊戲迴圈, 牌局/狀態邏輯, A/B 測試, 玩家分群留存分析 (BI/Telemetry) 與線上遊戲維運節奏 | Gameplay Logic / Online Game Backend / LiveOps Data |
| ByteDance 錢包資料層 (~`5M QPS` 全球 / ~`2M QPS` 單 DC / `99.99%` SLO / `user_id` & `order_id` 分片 / 跨 DC 容錯與對帳) | 可直接對應大型線上遊戲的"帳戶/虛寶經濟帳本, 防刷防複製一致性, 跨區服容災, 高併發大廳/商城/交易行" | Multiplayer Server / Economy Ledger / LiveOps Platform |
| TSMC MLOps GPU 排程器 (K8s, Istio, Redis, 將 $n$ 個推論任務緊密塞入 $m$ 張 GPU 資源池) | 算力池調度與 Bin-Packing 思維可直接遷移至 Dedicated Game Server (DGS / Agones) 節點混部與雲端渲染管線 | Game Server Infra / Cloud Gaming / Build & Asset Farm |
| Change Healthcare Tech Lead (5 人團隊, Go + Java 共用框架 EventBus / Secret Manager, 90%+ 測試, CI/CD 與安全稽核) | 跨團隊 Shared SDK 抽象, Code Review 規範, Tech Design RFC 與自動化品質門檻 | Staff / Lead / Online Platform |
| AI Engineer (自驅開發多款 iOS 工具 App, 語音 Agent 原型與統一多模型 Agent SDK) | 快速原型開發, 原生行動端上架流程經驗與 AI NPC / 自動化 QA 工具整合 | Mobile Client / Tools & AI Workflows |

### 1.2 誠實邊界 (Do Not Claim)

以下項目嚴格依 [Resume.md](../../resume/Resume.md) 事實遵守, 面試或自我評估時不得誇大:

- **不可宣稱具備 AAA 3D 商業大作開發資歷**: Gamesofa 經歷為棋牌與線上遊戲功能及 BI 管線開發 (LAMP / JS / HTML5 / Win8), 並非 Unreal C++ / Unity 3D AAA 大作主力研發.
- **不可宣稱生產級 3D 渲染管線 / 自研 C++ 引擎實戰**: 履歷中的 C++ 屬於演算法解題等級, 尚未在生產環境主導 PBR Shader, Deferred/Forward+ 渲染器, 物理引擎確定性同步或網路底層 (ENet/QUIC) 開發.
- **不可宣稱主機平台 (Sony TRC / Xbox XR / Nintendo Lotcheck) 認證送審實戰**: 目前具備 iOS App Store 上架經驗, 但主機與高規格 PC/Mobile 記憶體認證調校屬於本路線圖需補強的領域知識.
- **管理幅度誠實揭露**: 履歷中正式帶領團隊人數為 `5` 人 (Change Healthcare Tech Lead), ByteDance 影響力主要來自跨團隊平台抽象與 Data SDLC 採用, 尚未擔任過多團隊 (20–60+ 人) 的遊戲工作室 Director.

---

## 2. 職涯階梯總覽與雙軌分流 (Progression Ladder & Dual-Track Fork)

遊戲工程組織在 `Senior` 之後會分化出強烈的專業領域 (Client/Gameplay, Engine/Graphics, Multiplayer Server/LiveOps, Tools/Build), 並在 `Staff` 之後進入 **IC (Individual Contributor)** 與 **Management** 雙軌分流:

```
Junior (0-2y) -> Mid (2-4y) -> Senior (4-7y) -> Staff / Lead (7-10y)
                                                      |
                  +-----------------------------------+-----------------------------------+
                  |                                                                       |
         [IC 技術專家軌]                                                         [Management 管理軌]
    Principal Engineer /                                                  Engineering Manager (EM) ->
    Technical Director (TD, IC)                                           Senior EM -> Director of Engineering
```

| 軌道路線 | 核心價值定位 | 權力來源 | 常見頭銜 |
| --- | --- | --- | --- |
| **IC 技術專家軌** (`Staff -> Principal / Technical Director`) | 解決全工作室最困難的技術瓶頸 (渲染效能, 網路同步架構, 跨平台引擎升級), 定義 1-3 年技術演進與工具鏈標準 | 架構影響力, 技術權威, RFC 審查權與關鍵系統落地 | Staff Engineer, Lead Engine Programmer, Principal Engineer, Technical Director (IC) |
| **Management 管理軌** (`Lead / EM -> Senior EM -> Director`) | 透過團隊設計, 跨職能協作 (Design / Art / QA / Production), 招聘培育, 預算與 Milestone 風險控管, 放大整個研發組織產出 | 人員編制, 績效晉升, 跨部門資源協調, 技術與商業決策權 | Engineering Manager, Lead Programmer (People), Technical Director (Mgmt), Director of Engineering |

> 實務提醒: 在部分遊戲工作室中, `Technical Director (TD)` 同時涵蓋部分管理職責或與 `Director of Engineering` 搭檔合作 (TD 管技術架構與跨 Art/Design 技術預算, Director of Eng 管團隊組織, 招聘, 排程與專案交付).

---

## 技能樹總覽 (Skill Tree Diagram)

下方技能樹呈現 `Junior -> Mid -> Senior -> Staff / Lead -> Principal / EM -> Director` 跨 `Client / Gameplay`, `Engine / Rendering` 與 `Multiplayer / LiveOps` 三大領域的前置相依與解鎖路徑 (互動點擊版見 [index.html](index.html)):

```mermaid
flowchart TD
  subgraph T1["Tier 1: Junior (0-2y)"]
    j_loop["Game Loop & 3D Math (Timestep / Quaternion)"]
    j_eng["Engine & State Machines (Unity C# / Unreal C++)"]
    j_net["Client-Server & BI Basics (HTTP / WS / Telemetry)"]
  end

  subgraph T2["Tier 2: Mid (2-4y)"]
    m_ecs["ECS / DOD & Gameplay Systems (SoA / Object Pool)"]
    m_prof["Asset Pipeline & Profiling (ASTC / LOD / GC Fix)"]
    m_econ["Economy & Matchmaking Worker (Redis / SQL / Queue)"]
  end

  subgraph T3["Tier 3: Senior (4-7y)"]
    s_netcode["Multiplayer Netcode (Prediction / Rewind / UDP)"]
    s_render["Rendering & Physics (PBR / Forward+ / GPU Culling)"]
    s_dgs["DGS & LiveOps (Agones / CAS Anti-Dupe / Hotfix)"]
  end

  subgraph T4["Tier 4: Staff / Lead (7-10y)"]
    st_arch["Cross-Boundary Scale & CI Budgets (Spatial Grid / RFC)"]
    st_lead["Tech Leadership & Trade-offs (Art & Design Alignment)"]
  end

  subgraph T5["Tier 5: Principal / EM (10-13y)"]
    p_ic["Principal / Technical Director IC (Engine TCO / TRC)"]
    p_em["Engineering Manager / Senior EM (Pods / Tech Debt Quota)"]
  end

  subgraph T6["Tier 6: Director (12+y)"]
    d_dir["Director of Engineering / Studio TD (Org / CCU Cost / Launch)"]
  end

  j_loop --> m_ecs
  j_eng --> m_ecs
  j_eng --> m_prof
  j_net --> m_econ

  m_ecs --> s_netcode
  m_econ --> s_netcode
  m_prof --> s_render
  m_ecs --> s_render
  m_econ --> s_dgs

  s_netcode --> st_arch
  s_render --> st_arch
  s_dgs --> st_arch
  s_netcode --> st_lead
  s_dgs --> st_lead

  st_arch --> p_ic
  st_lead --> p_em

  p_ic --> d_dir
  p_em --> d_dir
```

---

## 3. 全階梯能力矩陣 (Junior -> Director Competency Matrix)

### 3.1 Junior Game Engineer (L1 · 0–2 年)

- **Ownership 範圍**: 單一遊戲功能, UI 畫面, 基礎 NPC 行為或單一後端 API/腳本, 在明確 Spec 與 Mentor 指導下完成開發與除錯.
- **核心技術與協作能力**:
  - 理解 Game Loop, Fixed Timestep vs Variable Timestep (`Time.deltaTime` vs `FixedUpdate`), 避免 Frame Rate 依賴 Bug.
  - 掌握 2D/3D 基礎數學: 向量加減/點積/外積, 矩陣變換, 歐拉角 (Gimbal Lock) 與四元數 (Quaternion) 基礎使用.
  - 熟悉單一主力引擎 (Unity C# 或 Unreal C++ / Blueprints) 生命週期, Prefab/Actor 實例化與基本記憶體意識.
  - 基礎 UI, Input Action, Audio 觸發與 Animator / Animation State Machine 串接.
  - 使用 Profiler 找出明顯的 GC Alloc 尖峰或單一幀卡頓來源.
- **關鍵交付物 (Key Deliverables)**: 穩定的 Gameplay 小功能模組, 無明顯 Memory Leak 的 UI 頁面, 補齊單元測試或自動化 Smoke Case, 清晰的 PR 說明.
- **KPI / 成功指標**: 功能 Bug 重開率低, 按 Sprint 預期交付, Code Review 修正輪數逐季下降, Crash-free 穩定.
- **晉升訊號 (Promotion Signals)**: 能獨立拆解中等複雜度需求並主動在卡關時給出排查線索, 不需要資深工程師手把手寫邏輯.
- **常見阻礙與 Anti-Patterns**: 只會複製貼上教學程式碼, 在 `Update()` 內反覆 `Find()` 或配置臨時物件引發 GC 卡頓, 改完邏輯不測邊界條件 (如斷線/切換場景/連點).

### 3.2 Mid-Level Game Engineer (L2 · 2–4 年)

- **Ownership 範圍**: 獨立負責完整子系統 (如戰鬥技能框架, 背包與商店系統, Matchmaking Worker, 載具/角色控制器, 資產匯入管線).
- **核心技術與協作能力**:
  - 熟練區分 OOP Component 模式與 Data-Oriented / ECS 思維, 理解 Cache Locality 與物件池 (Object Pooling) 對大量實體的效能意義.
  - 深入引擎細節: Unity IL2CPP / Addressables 非同步載入與卸載; 或 Unreal UObject GC Clusters / Replication 基礎.
  - 資產管線與記憶體預算: 紋理壓縮格式 (ASTC/BCn/ETC2), Mipmap, Mesh LOD, Audio Bank 載入釋放.
  - 效能分析實戰: 看懂 CPU Main Thread vs Render Thread vs GPU 瓶頸, Draw Call / SetPass 數量, Batching 失效原因.
  - 與企劃 (Design) 和美術 (Art) 溝通技術限制, 能把模糊需求轉成可維護的資料驅動 (Data-Driven) 配置表.
- **關鍵交付物 (Key Deliverables)**: 可擴展的子系統架構, 效能優化報告 (優化前後幀時間數據), 資產檢查工具或自動化驗證腳本.
- **KPI / 成功指標**: 子系統線上 Crash Rate < 0.1%, 幀時間預算達標 (如穩定 60 FPS / 16.6 ms 內), 減少企劃/美術重複手動作業時間.
- **晉升訊號 (Promotion Signals)**: 開始思考"資料流, 記憶體生命週期與他人如何使用我的系統", 能指導 Junior 並做出高品質 Code Review.
- **常見阻礙與 Anti-Patterns**: 過度設計 (Over-engineering) 抽象層導致企劃改數值都要改程式碼; 忽略非同步載入造成的資源洩漏或 Race Condition; 只看自己模組不管整體 Frame Budget.

### 3.3 Senior Game Engineer (L3 · 4–7 年)

- **Ownership 範圍**: 跨模組關鍵領域主責 (如整體戰鬥與網路同步核心, 渲染管線優化, Dedicated Server 編排與壓測, LiveOps 熱更新與防作弊架構).
- **核心技術與協作能力**:
  - **Client/Engine**: PBR 材質, Forward+ vs Deferred 渲染取捨, GPU Instancing / Occlusion Culling, 自訂 Shader 與 Render Pass 除錯.
  - **Multiplayer & Physics**: Client-Side Prediction, Server Reconciliation, Lag Compensation (Hitbox 回溯), Snapshot Interpolation, 確定性物理與浮點誤差控制, Reliable UDP/QUIC 封包設計.
  - **Server & LiveOps**: Agones / K8s DGS 自動擴縮容與 Gracefully Drain, 高並發經濟帳本防複製 (Idempotency + CAS), Crash Symbolication, 熱更與 DLC 分發管線.
  - 主導跨模組 Technical Design Document (RFC), 能在性能, 開發速度, 包體大小與記憶體之間做出可量化的架構取捨.
- **關鍵交付物 (Key Deliverables)**: 專案核心技術支柱系統, 壓力測試與 Bottleneck 根因剖析報告, 線上重大事故 Post-mortem 與永久防呆機制.
- **KPI / 成功指標**: 關鍵領域 P99 幀時間 / Tick Rate 穩定性, 伺服器 Tick 抖動率與單核承載玩家數 (CCU/Core), 線上重大故障 MTTR 與零經濟複製漏洞.
- **晉升訊號 (Promotion Signals)**: 成為團隊遇到最棘手 Bug (跨引擎, 網路抖動, 非確定性 Desync) 時的第一求助對象; 產出能讓整組工程師複用的抽象或工具.
- **常見阻礙與 Anti-Patterns**: 成為"英雄式單點瓶頸 (Hero Syndrome)"不寫文件也不授權; 只追求炫技的底層優化卻拖延遊戲可玩里程碑 (Vertical Slice); 跨職能溝通用純技術術語壓迫企劃/美術.

### 3.4 Staff / Lead Game Engineer (L4 · 7–10 年)

- **Ownership 範圍**: 橫跨整個專案或多個遊戲團隊的技術架構與核心管線 (如整套 Online Services, 跨平台效能基線, 引擎客製化分支與建置管線, 全組工程品質標準).
- **核心技術與協作能力**:
  - **系統架構全域觀**: 解決跨 Client-Server-Infra 邊界的系統級問題 (如 100 人 Battle Royale 的網路頻寬, 空間分區 Interest Management 與 DGS 成本模型).
  - **跨職能技術對齊**: 與 Lead Designer / Art Director / Tech Art Lead 共同制定全遊戲 Frame Budget (CPU/GPU/RAM/VRAM/Network), 並透過 CI 自動化門禁守住底線.
  - **技術決策與還債**: 推動高風險重構或技術遷移 (如舊網路層遷往新 Replication 框架, Unity 升級, 從單體大廳拆分為微服務) 而不中斷內容產線.
  - 主持跨組 RFC 審查, 面試校準資深人才, 培養多位 Senior 成為獨立領域 Owner.
- **關鍵交付物 (Key Deliverables)**: 專案級 Technical Architecture Blueprint, CI 效能/記憶體自動迴歸門禁, 跨團隊共用的 Online/Client SDK, 可落地的技術債償還路線圖.
- **KPI / 成功指標**: 專案各平台達標率 (如低階機 30fps / 主流 60fps), 自動化建置與資產烘焙時間 (Build/Cook Time) 縮短比例, Senior 工程師留任與成長速度.
- **晉升訊號 (Promotion Signals)**: 影響力超越單一子系統, 能預見 6–12 個月後的里程碑災難 (如 Beta 階段記憶體爆倉或開服尖峰雪崩) 並提前拆彈.
- **常見阻礙與 Anti-Patterns**: 脫離實作與 Profiler 只畫 PPT 架構圖; 無法說"不", 讓企劃無限疊加無法負荷的線上機制; 陷入與美術/企劃的零和衝突而非給出技術替代方案.

### 3.5 Principal Engineer / Technical Director (IC 軌) & Engineering Manager / Senior EM (管理軌) (L5 · 10–13 年)

在此層級正式進入雙軌差異:

#### Track A (IC): Principal Engineer / Technical Director (IC)
- **Ownership 範圍**: 全工作室共用技術底座, 跨專案引擎策略, 難度最高的基礎研究 (自研圖形特性, 下一代 MMO 分散式無縫世界拓撲, AI 內容生產管線).
- **核心能力**:
  - **Build vs Buy vs Fork 決策**: 深度評估自研引擎 vs Unity vs Unreal (授權費, 原始碼維護人力, 招聘市場, 多平台支援風險).
  - **Platform Certification 架構級拆彈**: 在架構期就規避 Sony TRC / Xbox XR / Nintendo Lotcheck / Mobile Thermal Throttling 的結構性衝突.
  - 定義工作室層級的 Coding Standards, Profiling Culture 與技術前瞻性 PoC.
- **KPI**: 跨專案基礎設施複用率, 重大技術風險清零, 解決無法靠外部採購解決的核心效能/成本上限.
- **晉升訊號 / 阻礙**: 能否把個人深厚技術轉化成全工作室可複製的資產; 阻礙通常是"象牙塔架構"與遊戲商業發行節奏脫節.

#### Track B (Mgmt): Engineering Manager / Senior EM
- **Ownership 範圍**: 管理 1–3 個跨領域工程團隊 (10–35 人, 如 Client Team + Server Team + Tools Team), 負責人員招募, 績效考核, 職涯輔導與交付排程.
- **核心能力**:
  - **團隊拓撲與協作契約**: 依 Conway's Law 設計 Feature Pod (Gameplay + Client + Server + QA) vs Platform Team (Engine/Online/Build) 邊界.
  - **Delivery & Scope 談判**: 與 Producer / Game Director 在 Milestone Gating (Vertical Slice -> Alpha -> Beta -> Gold) 進行 Scope 砍削與技術債配額 (保留 15–20% 容量).
  - 處理低績效輔導 (PIP), 資深人才留任, 預防 Crunch 倦怠與建立心理安全感.
- **KPI**: Milestone 準時交付率, 工程團隊健康度與離職率, 招聘漏斗轉換與新進人員 Onboarding 週期.
- **晉升訊號 / 阻礙**: 組織即使在自己休假時仍能穩定運作與做出正確技術取捨; 阻礙通常是事必躬親 (Micromanagement) 或不敢做艱難的人事與砍功能決策.

### 3.6 Director of Engineering / Studio Technical Director (L6 · 12+ 年)

- **Ownership 範圍**: 整個遊戲研發部門或複數產品線 (30–150+ 名工程師), 對 CEO / Studio Head / VP of Engineering 負責技術戰略, 研發預算, 交付品質與 LiveOps 商業永續性.
- **核心技術與領導力**:
  - **組織拓撲與多專案佈局**: 規劃 Engine / Gameplay / Online / Tools & DevOps 四大職能組織結構, 決定哪些能力收斂為 Studio Shared Tech Group.
  - **成本, 雲端與 LiveOps 商業風險**: 掌控 DGS 伺服器單位成本 (Cost per CCU-hour), CDN 流量預算, AAA 一次性發行風險 vs LiveOps 長線運維風險管理 (開服災備, 經濟通膨/複製緊急止損協議).
  - **Milestone 關口治理**: 主導 Go / No-Go 技術審查 (Vertical Slice 技術可行性 -> Alpha 功能鎖定 -> Beta 效能/封測壓測 -> Gold Master/Cert -> LiveOps 24/7 SLA).
  - **高階溝通與人才梯隊**: 向高管與發行商翻譯技術風險與商業成本, 培養下一代 EM 與 Staff/Principal 接班梯隊.
- **關鍵交付物 (Key Deliverables)**: 1–3 年工作室技術白皮書, 年度 HC 與雲端/工具預算案, 跨專案災難復原與安全合規機制 (GDPR/COPPA/反作弊法遵), 資深職位晉升委員會制度.
- **KPI / 成功指標**: 專案如期上線且首週 Crash-free > 99.5%, 伺服器單位玩家營運成本持續下降, 工程人才密度與 Internal Mobility 健康度, Zero P0 資安或經濟災難.
- **晉升訊號 / 阻礙**: 將技術策略轉化為商業競爭優勢 (更快的內容迭代週期, 更低的雲端單位成本, 更高的多平台首發良率); 阻礙是無法從純技術視角抽離, 無法與商業/發行/創意領導層建立信任聯盟.

---

## 4. 各階段實戰學習與執行檢核清單 (Execution Checklist)

### Phase A: Junior -> Mid (基礎引擎, 數學與單機效能)
- [ ] 手寫 Fixed Timestep (`dt` accumulator + clamp + render interpolation alpha) 與向量/四元數運算驗證 ([guide.md §1.1–1.2](guide.md#11-game-loop-與-fixed--variable-timestep)).
- [ ] 使用 Unity Profiler / Unreal Insights 分析並修復一處 GC Alloc 尖峰與 Draw Call 過高問題, 將幀時間壓進 16.6 ms (60 FPS).
- [ ] 實作物件池 (Object Pool) 與至少一個完整可擴展的 Gameplay 狀態機 (角色控制器或技能系統, 含 Input Buffering).
- [ ] 完成 2D/3D 資產管線實操: 設定紋理壓縮 (ASTC/BC7), LOD 層級與非同步資源載入/釋放驗證無 Memory Leak.

### Phase B: Mid -> Senior (渲染, 物理, 多人同步與線上架構)
- [ ] 掌握 PBR 渲染與 Forward+ vs Deferred 管線差異, 能讀懂 RenderDoc / PIX 單幀 GPU Draw Call 與 Overdraw.
- [ ] 實作具備 Client-Side Prediction, Server Reconciliation 與 Snapshot Interpolation 的多人移動/射擊原型 ([guide.md §2.3](guide.md#23-multiplayer-networking預測對帳與延遲補償)).
- [ ] 設計一套具備冪等性與樂觀鎖 (CAS) 的遊戲經濟/背包交易服務, 並完成 2x 尖峰流量壓測 (可對位 ByteDance 錢包資料層經驗).
- [ ] 撰寫至少一份跨模組 Technical Design RFC, 包含 CPU/RAM/Network 預算估算, 壓測數據與失敗降級方案.

### Phase C: Senior -> Staff / Lead (分散式伺服器編排, 反作弊與 LiveOps)
- [ ] 設計 Dedicated Game Server (Agones/K8s) 自動擴縮容與 Gracefully Drain 架構, 確保開服突波不掉對局且閒置成本可控 ([guide.md §2.4](guide.md#24-dedicated-game-server-編排與開服突波治理)).
- [ ] 建置完整反作弊分層防線: 伺服器權威校驗 (移動/射線/CD/戰爭迷霧過濾) + 經濟異常對帳告警 + 用戶端完整度策略.
- [ ] 落地 LiveOps 熱更新, Feature Flag 灰度發布與 Crash Symbolication 全鏈路 CI/CD 門禁 (含自動化 Frame Time / Memory 迴歸偵測).

### Phase D: Principal / EM -> Director (策略, 多平台合規與組織設計)
- [ ] 完成一份"Custom Engine vs Unity vs Unreal"與"Perforce/Zen vs Git LFS"技術選型 TCO 評估報告 ([guide.md §3.2](guide.md#32-custom-engine-vs-unity-vs-unreal-商業與技術權衡)).
- [ ] 建立多平台認證檢查表 (Console TRC/XR/Lotcheck 與 Mobile 散熱/記憶體上限) 並嵌入專案 Milestone Gating (Vertical Slice -> Alpha -> Beta -> Gold -> Live).
- [ ] 設計一個 30+ 人的遊戲工程組織拓撲 (Client / Gameplay / Online / Engine / Tools), 包含預算模型 (CCU 成本) 與開服災難止損 Playbook.
