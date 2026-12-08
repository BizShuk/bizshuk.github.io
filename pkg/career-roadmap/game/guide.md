# Game Engineer 深度技術架構與 Grill-Me 實戰指南 (Junior -> Director)

本指南涵蓋遊戲工程從底層單機幀迴圈, 渲染與多人網路同步, 到大規模 Dedicated Game Server 編排與工作室技術戰略組織設計的完整技術實戰手冊, 並附帶跨越全職涯階梯 (Junior -> Director) 的 14 題高標準面試與 Grill-Me 題庫 (含強項參考答案與評分規準 Evaluation Rubric).

> 配合閱讀: [職涯階梯與晉升檢核清單 (README.md)](README.md) · [互動式網頁版 (index.html)](index.html)

---

## 目錄

1. [Foundations (Junior / Mid): 迴圈, 數學, 引擎底層與幀時間剖析](#1-foundations-junior--mid-迴圈-數學-引擎底層與幀時間剖析)
   - [1.1 Game Loop 與 Fixed / Variable Timestep](#11-game-loop-與-fixed--variable-timestep)
   - [1.2 Vector / Matrix / Quaternion 數學與數值陷阱](#12-vector--matrix--quaternion-數學與數值陷阱)
   - [1.3 引擎執行期對比 (Unity C# vs Unreal C++) 與 ECS vs OOP](#13-引擎執行期對比-unity-c-vs-unreal-c-與-ecs-vs-oop)
   - [1.4 資產管線, 狀態機與 Frame Time Profiling](#14-資產管線-狀態機與-frame-time-profiling)
2. [Systems & Scale (Senior / Staff): 渲染, 物理, 多人網路與 LiveOps](#2-systems--scale-senior--staff-渲染-物理-多人網路與-liveops)
   - [2.1 渲染管線與 Shaders (PBR, Forward+, Deferred, GPU Culling)](#21-渲染管線與-shaders-pbr-forward-deferred-gpu-culling)
   - [2.2 物理引擎與確定性 (Determinism) 取捨](#22-物理引擎與確定性-determinism-取捨)
   - [2.3 Multiplayer Networking: 預測, 對帳與延遲補償](#23-multiplayer-networking-預測-對帳與延遲補償)
   - [2.4 Dedicated Game Server 編排與開服突波治理 (Agones)](#24-dedicated-game-server-編排與開服突波治理-agones)
   - [2.5 反作弊權威校驗與 LiveOps Telemetry / 熱更管線](#25-反作弊權威校驗與-liveops-telemetry--熱更管線)
3. [Strategy & Org Design (Principal / TD / Director): 戰略, 合規與組織](#3-strategy--org-design-principal--td--director-戰略-合規與組織)
   - [3.1 跨職能協作契約與全遊戲預算治理](#31-跨職能協作契約與全遊戲預算治理)
   - [3.2 Custom Engine vs Unity vs Unreal 商業與技術權衡](#32-custom-engine-vs-unity-vs-unreal-商業與技術權衡)
   - [3.3 多平台認證合規 (TRC/XR/Lotcheck) 與 Milestone Gating](#33-多平台認證合規-trcxrlotcheck-與-milestone-gating)
   - [3.4 組織拓撲, 雲端單位成本與 AAA vs LiveOps 發行風險](#34-組織拓撲-雲端單位成本與-aaa-vs-liveops-發行風險)
4. [面試與 Grill-Me 實戰題庫 (Q1 – Q14, 含評分規準)](#4-面試與-grill-me-實戰題庫-q1--q14-含評分規準)

---

## 1. Foundations (Junior / Mid): 迴圈, 數學, 引擎底層與幀時間剖析

### 1.1 Game Loop 與 Fixed / Variable Timestep

遊戲必須同時滿足兩個衝突目標: **物理與網路邏輯需要固定步長 (Fixed Timestep, 例如 60 Hz = 16.666 ms)** 以維持穩定碰撞與重現性; **畫面渲染則依螢幕更新率浮動 (60/120/144 Hz 或掉幀到 30 Hz)**.

常見錯誤是直接在可變幀時間內累加位置或依賴固定迴圈次數, 導致 144Hz 螢幕跑得比 60Hz 快, 或玩家切換視窗回來時 `dt` 暴增造成穿牆 (Tunneling). 工業標準解是 **Glenn Fiedler 的 Semi-Fixed Timestep Accumulator + Render Interpolation**:

```cpp
// C++ / C# 通用工業標準 Fixed Timestep Accumulator 模式
constexpr double FIXED_DT = 1.0 / 60.0;       // 物理與模擬步長 (16.667 ms)
constexpr double MAX_FRAME_DT = 0.25;         // 防止中斷點或卡頓引發 Spiral of Death

double accumulator = 0.0;
double currentTime = GetHiResTime();

while (running) {
    double newTime = GetHiResTime();
    double frameTime = std::min(newTime - currentTime, MAX_FRAME_DT); // Clamp!
    currentTime = newTime;
    accumulator += frameTime;

    ProcessInput(); // 收集本幀輸入並標記輸入佇列 (Input Buffering)

    while (accumulator >= FIXED_DT) {
        PreviousState = CurrentState;
        StepSimulation(CurrentState, FIXED_DT); // 確定性物理/玩法邏輯步進
        accumulator -= FIXED_DT;
    }

    // 渲染內插係數 alpha in [0, 1), 消除物理 60Hz 與渲染 120Hz/144Hz 的微卡頓 (Judder)
    double alpha = accumulator / FIXED_DT;
    RenderState interpolated = Lerp(PreviousState, CurrentState, alpha);
    Render(interpolated);
}
```

**關鍵細節**:
- **Spiral of Death 保護**: 若單次 `StepSimulation()` 耗時超過 `FIXED_DT`, `accumulator` 會無限堆疊導致每幀模擬次數越來越多直到卡死. 實務上必須加上 `MAX_FRAME_DT` clamp 並限制單幀最大 `substeps` (例如最多 4 次).
- **Render Interpolation**: 沒有 `alpha` 內插時, 120Hz 螢幕會出現"偶爾連續兩幀畫同一物理狀態"的肉眼抖動.

### 1.2 Vector / Matrix / Quaternion 數學與數值陷阱

| 數學原語 | 遊戲實戰核心應用 | 常見 Bug 與效能陷阱 |
| --- | --- | --- |
| **Dot Product ($a \cdot b$)** | 判定敵人是否在視野錐內 (`dot(forward, dirToTarget) > cos(fov/2)`), 計算速度在斜坡法線上的投影 | 忘記先 `Normalize()`, 或向量為零向量時除以 `0` 產生 `NaN` 污染整個 Transform 樹 |
| **Cross Product ($a \times b$)** | 求表面法線, 建構局部座標系 (`Right = Cross(Up, Forward)`), 判定目標在角色左側或右側 | 混淆 **Unity (左手座標系 Y-up)** 與 **Unreal (左手座標系 Z-up)** 與 **glTF/OpenGL (右手座標系 Y-up)** 的外積方向 |
| **4x4 Matrix (MVP)** | Model -> World -> View -> Clip Space 變換, 骨骼蒙皮 (Skinning Palette) | 非等比縮放 (Non-uniform Scale) 直接用 Model Matrix 乘以法線會導致光照方向歪斜, 必須使用逆轉置矩陣 $(M^{-1})^T$ |
| **Quaternion ($q = w + xi + yj + zk$)** | 3D 旋轉插值, 攝影機跟隨, 避免歐拉角萬向鎖 (Gimbal Lock) | 插值時忘記檢查 `dot(q1, q2) < 0` 取反 (Shortest Path), 導致角色旋轉繞遠路 300 度; 短角度插值用 `NLERP` 即可, 僅在需嚴格等角速度時才用較昂貴的 `SLERP` |

### 1.3 引擎執行期對比 (Unity C# vs Unreal C++) 與 ECS vs OOP

| 比較維度 | Unity (C# / Mono / IL2CPP) | Unreal Engine (C++ / UObject) |
| --- | --- | --- |
| **語言與執行期** | C# 編譯為 IL, 上架時透過 IL2CPP 轉 C++ 再靜態編譯以避開 iOS/Console JIT 禁令 | 原生 C++ 編譯, 搭配 UHT (Unreal Header Tool) 生成 Reflection 與序列化資訊 |
| **記憶體與 GC** | Boehm / Incremental GC; `class` 配置於 Managed Heap, Boxing/LINQ/Coroutine 易造成 GC Spike | 無自動通用垃圾回收, 但 `UObject` 衍生類由 Unreal Object GC (Mark-Sweep + Clustering) 管理; 原生指標需嚴守 `TWeakObjectPtr` / `UPROPERTY()` |
| **開發效率 vs 上限** | 迭代快, 行動端包體小, 但複雜圖形客製需熟悉 SRP (URP/HDRP) 與 Burst/Jobs | 開箱即用高品質渲染 (Lumen/Nanite) 與原生多人複製框架, 但編譯時間長, 工具鏈與 DDC 體積龐大 |

#### OOP Component vs Data-Oriented ECS 記憶體佈局差異

傳統 OOP `MonoBehaviour` / `AActor` 將邏輯與資料混在 Heap 上各處分散的物件中, 每次遍歷 5,000 顆子彈時 CPU 都在等待 L1/L2 Cache Miss (Pointer Chasing). **ECS (Entity-Component-System)** 將相同 Component 組合歸類到同一 **Archetype Chunk (SoA 連續記憶體)**:

```csharp
// OOP 模式: 每個 Bullet 是一個獨立 Heap 物件, 遍歷時大量 Cache Miss + GC 追蹤
class BulletOOP : MonoBehaviour {
    public Vector3 Position;
    public Vector3 Velocity;
    public string DebugName; // 冷資料混在熱迴圈結構內, 擠爆 64B Cache Line!
    void Update() { Position += Velocity * Time.deltaTime; }
}

// ECS / DOD 模式: 連續緊密陣列 (Structure of Arrays), CPU Hardware Prefetcher 滿載 + SIMD 友善
struct BulletChunk {
    public float[] PosX, PosY, PosZ; // 僅放熱路徑欄位, 100% Cache Line 利用率
    public float[] VelX, VelY, VelZ;
    public int Count;
}
```

### 1.4 資產管線, 狀態機與 Frame Time Profiling

- **資產記憶體與紋理壓縮**:
  - 絕不可在 Runtime 上傳未壓縮 RGBA8888 貼圖 (一張 4K RGBA8 佔 `64 MB` VRAM).
  - Desktop/Console 採用 **BC7** (高品質彩色) / **BC5** (法線貼圖兩通道); Mobile 採用 **ASTC 4x4 / 6x6** (取代舊式 ETC2/PVRTC).
  - 開啟 **Mipmaps** 防止遠景貼圖閃爍 (Aliasing) 並節省 Texture Cache 頻寬, 搭配 **Mesh LOD (LOD0 -> LOD1 -> LOD2 -> Cull)** 控制頂點數量.
- **UI / Input / Audio / Animation 狀態機細節**:
  - **Input Buffering & Coyote Time**: 動作遊戲在落地前 100 ms 按下跳躍應緩衝至落地瞬間觸發; 離開平台邊緣 80 ms 內仍允許起跳, 這是"手感"工程化核心.
  - **UI 重繪陷阱**: Unity UGUI 中單一 `Canvas` 下只要有一個元素每幀改動 (如倒數計時文字), 整個 Canvas 的 Mesh 都會重新 Rebuild. 必須依更新頻率切分靜態與動態 `Sub-Canvas`.
  - **Audio Bank**: 背景長音樂採 Streaming 解碼, 短促高頻音效 (槍聲/腳步) 預先解壓駐留記憶體並限制同時間最大發聲數 (Voice Stealing) 防止爆音.
- **Frame Time Profiling 鐵律 (60 FPS = 16.67 ms 總預算)**:
  1. 先判定是 **CPU Bound** (Main Thread / Render Thread) 還是 **GPU Bound** (`Present` 等待或 GPU Fragment/Vertex 滿載).
  2. CPU Bound 優先檢查: C# GC Alloc (`0 B/frame` 為目標), 單幀大量 `Instantiate/Destroy` (改用 Object Pool), 無效物理 Raycast 或高頻 Animator 求值.
  3. Render Thread Bound 優先檢查: Draw Calls / SetPass Calls 過高 -> 啟用 **SRP Batcher / GPU Instancing / Texture Atlas** 合併材質狀態切換.
  4. GPU Bound 優先檢查: 半透明重疊造成的 **Overdraw** (粒子特效層層疊加吃光 Fillrate), 過高的 Shadow Map 解析度或過多動態點光源.

---

## 2. Systems & Scale (Senior / Staff): 渲染, 物理, 多人網路與 LiveOps

### 2.1 渲染管線與 Shaders (PBR, Forward+, Deferred, GPU Culling)

- **PBR (Physically Based Rendering)**: 基於能量守恆 (漫反射 + 鏡面反射總和不超過入射光), 工業標準為 **Metallic-Roughness Workflow** (`Albedo`, `Metallic`, `Roughness`, `Normal`, `AO`).
- **渲染路徑架構取捨**:

| 渲染架構 | 原理與光影複雜度 | 優點 | 致命缺點與適用場景 |
| --- | --- | --- | --- |
| **Forward Rendering** | 每個物件針對影響它的光源逐一著色 ($O(\text{Objects} \times \text{Lights})$) | 支援硬體 MSAA, 完美處理透明物體, 極低 G-Buffer 頻寬 | 多動態光源場景效能雪崩; 適合行動端與簡易 3D 遊戲 |
| **Deferred Rendering** | Pass 1 寫入 G-Buffer (Albedo/Normal/Roughness/Depth); Pass 2 螢幕空間計算光源 ($O(\text{Pixels} + \text{Lights})$) | 可輕鬆支撐數百盞動態光源, 解耦幾何與光照複雜度 | G-Buffer 吃光 VRAM 與行動端 Tile Memory 頻寬; **無法處理半透明物體** (仍需額外 Forward Pass), 不支援傳統 MSAA |
| **Forward+ / Clustered** | Compute Shader 先將視錐體切割為 3D Clusters 並建立每個 Cluster 的光源索引列表, 再走 Forward 著色 | 保留 MSAA 與透明物支援, 同時擁有近乎 Deferred 的多光源擴展性 | 實作與除錯門檻較高; 現代 PC/Console 與高階手遊 (如 URP Forward+) 主流 |

- **GPU-Driven Rendering (Instancing & GPU Culling)**: 當場景有數十萬根草或建築模組時, CPU 逐一做 Frustum Culling 會塞爆 Render Thread. 改由 **Compute Shader** 在 GPU 端同時執行 **Frustum + Hi-Z Occlusion Culling**, 將可見物件實例寫入 `AppendBuffer`, 再以 `DrawMeshInstancedIndirect` 單次呼叫完成繪製.

### 2.2 物理引擎與確定性 (Determinism) 取捨

1. **為何浮點數預設不確定 (Non-Deterministic)?** 不同 CPU 架構 (x86 SSE vs ARM NEON), 編譯器 FMA (Fused Multiply-Add) 優化, 數學函式庫 (`sin`/`cos` 實作差異) 與實體模擬更新順序都會讓 IEEE-754 產生末位誤差, 經 100 幀蝴蝶效應後兩台電腦會完全脫鉤 (Desync).
2. **兩大領域同步模型**:
   - **Deterministic Lockstep (格鬥遊戲 / RTS 如 StarCraft)**: 僅傳輸玩家"輸入指令", 所有端用 **定點數 (Fixed-Point Math, 如 Q16.16)** 與嚴格排序的實體迴圈算出完全一致結果. 優點是 1000 個單位也只需極小頻寬; 缺點是任何單一玩家卡頓會拖慢全場 (格鬥遊戲則透過 **Rollback Netcode / GGPO** 預先猜測輸入並在收到真實輸入時回滾重算).
   - **Server-Authoritative State Sync (FPS / Battle Royale / MMO)**: 伺服器全權跑物理, 客戶端接收實體狀態快照. 不要求跨平台位元級確定性, 但必須用 **Broadphase (BVH / Sweep and Prune)** 加速碰撞檢測, 並對高速子彈開啟 **Continuous Collision Detection (CCD)** 防止穿透薄牆.

### 2.3 Multiplayer Networking: 預測, 對帳與延遲補償

```
[Client] Input#42 (t=100ms) ---> 立即本地預測移動 (Client-Side Prediction)
   |                              將 Input#42 + 預測座標存入 Ring Buffer
   v
(Network RTT = 80ms)
   |
   v
[Server] 收到 Input#42 ---> 權威模擬移動 ---> 廣播 Snapshot (lastAckInput=42, pos=P_srv)
   |
   v
[Client] 收到 P_srv:
   1. 取出 Ring Buffer 中 Input#42 當初預測的 P_pred
   2. 若 |P_srv - P_pred| < 閾值 -> 預測正確, 丟棄 #42 以前紀錄
   3. 若偏差過大 -> 將位置重置為 P_srv, 並"重播 (Replay)"#43..#46 尚未確認的本地輸入 (Server Reconciliation)
```

- **遠端玩家渲染 (Snapshot Interpolation)**: 本機看到的"其他玩家"並非即時位置, 而是故意延遲 `100 ms` (約 2–3 個 Server Snapshot 間隔) 在兩個已知伺服器快照之間平滑內插, 以吸收網路抖動 (Jitter) 與單一封包遺失.
- **射擊延遲補償 (Lag Compensation / Hitbox Rewind)**: 玩家 A (RTT=100ms) 在畫面中瞄準並開槍命中正在移動的 B, 因 B 的畫面已被延遲 100ms, 伺服器若用"現在時刻"判定必定空槍. 正確做法是伺服器保存所有玩家過去 `~250ms` 的 Hitbox 歷史 Ring Buffer, 收到 A 的開槍封包時依 `packetTimestamp - interpDelay` **將世界 Hitbox 倒帶回 A 開槍瞬間的狀態**進行射線檢測 (但上限鎖定 200-250ms 防止高 Ping 玩家在牆後被擊殺的糟糕體驗).
- **傳輸協定選型 (Reliable UDP / QUIC vs TCP)**:
  - **絕不用單一 TCP 傳即時動作狀態**: TCP 的 **Head-of-Line (HoL) Blocking** 會讓單一封包遺失卡住後續所有最新位置更新, 造成數百毫秒凍屏.
  - **Custom Reliable UDP (ENet / KCP / RakNet) 或 QUIC Multi-Stream**: 區分通道類型 — 玩家座標/瞄準走 **Unreliable Sequenced** (丟了就丟了, 永遠只取最新封包); 技能觸發/死亡結算走 **Reliable Ordered**.

### 2.4 Dedicated Game Server 編排與開服突波治理 (Agones)

對比高併發電商/錢包微服務 (Stateless, 隨時可 Kill 重啟), Dedicated Game Server (DGS) 是 **Stateful 且有長達 20–40 分鐘對局生命週期** 的有狀態程序, 不能隨便被 Kubernetes HPA 直接縮容殺掉!

業界標準解法是 **Kubernetes + Agones**:

```yaml
# Agones Fleet + FleetAutoscaler 生產級核心設定概念
apiVersion: "agones.dev/v1"
kind: Fleet
metadata:
  name: match-dgs-fleet
spec:
  replicas: 50                 # 維持 Warm Pool, 確保玩家配對後 < 500ms 進入 Ready 房間
  scheduling: Packed           # 優先塞滿同一 Node (Bin-packing) 讓閒置 Node 可徹底縮容省錢
  strategy:
    type: RollingUpdate        # 新版本只開新 Pod, 不中斷進行中的遊戲對局
  template:
    spec:
      ports:
        - name: game-udp
          containerPort: 7777
          protocol: UDP
      health:
        initialDelaySeconds: 5
        periodSeconds: 5
      sdkServer:
        grpcPort: 9357
      template:
        spec:
          containers:
            - name: game-server
              image: registry.studio.internal/game-server:v2.4.1
              resources:
                requests: { cpu: "1000m", memory: "2Gi" }
                limits:   { cpu: "1500m", memory: "2.5Gi" }
---
apiVersion: "autoscaling.agones.dev/v1"
kind: FleetAutoscaler
metadata:
  name: match-dgs-autoscaler
spec:
  fleetName: match-dgs-fleet
  policy:
    type: Buffer
    buffer:
      bufferSize: 20%          # 永遠保留 20% Ready 狀態的熱備份遊戲房應對開服突波
      minReplicas: 20
      maxReplicas: 500
```

- **Graceful Shutdown & Drain**: 遊戲服進程透過 Agones SDK 呼叫 `Allocate()` 後會被標記為受保護狀態, 即使觸發縮容也不會被驅逐, 直到對局結束呼叫 `Shutdown()` 才會釋放容器.
- **配對與區域分片 (Matchmaking & Region Sharding)**: 透過 OpenMatch 依據 `Skill (MMR) + Region Latency + Party Size` 撮合; 尖峰開服排隊必須引入 **Login Queue Token + Backpressure** 保護大廳與經濟資料庫不被 Thundering Herd 瞬間擊穿.

### 2.5 反作弊權威校驗與 LiveOps Telemetry / 熱更管線

- **Anti-Cheat 黃金法則 — Never Trust the Client**:
  - **伺服器權威驗證**: 移動速度與加速度積分檢查 (防加速/瞬移), 技能冷卻與資源餘額檢查, 射線視野遮蔽檢查 (防穿牆射擊).
  - **Server-Side Fog of War**: 不將戰場另一端玩家或未探索區域的座標傳給客戶端 (徹底根除純靠記憶體讀取的雷達/透視掛).
  - **數據與行為風控**: 追蹤異常爆頭率, 異常鎖頭角速度 (Aimbot), 虛寶異常產出對帳 (與電商/錢包三方對帳同源).
  - **Client-Side 防護**: Code Obfuscation, 記憶體加密, 在高競技 PC 遊戲輔以 Kernel-Level Anti-Cheat (如 EAC / BattlEye / Vanguard) 阻斷外部進程注入.
- **LiveOps Telemetry, Crash & Hotfix Pipeline**:
  - **Crash Symbolication**: Native C++ / IL2CPP 崩潰堆疊若無對應版本的 `.pdb` / `.dSYM` / `symbols.zip` 只是一堆記憶體位址; 每次 CI Build 必須自動上傳符號表至 Sentry / Backtrace.
  - **熱更新策略**:
    - 數值/活動/AB Test -> **Remote Config JSON** (秒級下發).
    - 美術資產/DLC -> **CDN Delta Patch + Addressables/Pak 分包** (Hash 校驗 + 斷點續傳).
    - 緊急邏輯修復 -> Unity 可藉 **HybridCLR / Lua / Puerts**, Unreal 可藉 **Pak Patch + Hotfix Config**, 繞過 App Store / Console 數天至兩週的 Binary 審核週期.

---

## 3. Strategy & Org Design (Principal / TD / Director): 戰略, 合規與組織

### 3.1 跨職能協作契約與全遊戲預算治理

技術總監 (TD) 與工程總監 (Director) 最核心的日常不是寫特定 Shader, 而是制定 **"讓 100 名美術, 企劃與工程師不會互相毀掉效能的系統契約"**:

| 預算項目 | 常見失控原因 | 系統化治理門禁 (Guardrails) |
| --- | --- | --- |
| **Frame Time (16.6 ms)** | 美術無上限疊加粒子與高面數模型, 企劃把複雜查詢塞進每幀 Update | 在 CI 與開發版開啟 On-screen HUD 預算面板, 依系統切分預算 (Gameplay 4ms / Animation 2ms / Physics 2ms / Render 6ms / Buffer 2.6ms), 超標即攔截資產提交 |
| **RAM / VRAM 上限** | 未設定 Texture Streaming Pool, 跨關卡資源殘留不釋放 | 依最低目標硬體 (如 4GB RAM 手機或 Xbox Series S) 設硬上限 80% 紅線, Daily Automated Soak Test 跑 4 小時自動偵測記憶體階梯成長 |
| **Asset Cook & Build Time** | 美術修改一張貼圖導致全組重新編譯 Shader 30 分鐘 | 部署 **Unreal DDC (Derived Data Cache) / Zen Server + Incredibuild / FastBuild 分散式編譯**, 維持增量編譯 < 3 分鐘 |

### 3.2 Custom Engine vs Unity vs Unreal 商業與技術權衡

| 決策維度 | 自研引擎 (Custom C++/Rust) | Unity | Unreal Engine 5 |
| --- | --- | --- | --- |
| **適用產品類型** | 超長線旗艦專屬賽道 (如大型沙盒, 極致 2D/特定手遊), 或大廠累積 10 年+ 資產底座 | 跨平台手遊, 2D/中輕度 3D, 快速原型, 中大型跨端商業遊戲 | 高畫質 AAA 3D PC/Console, 開放世界, 寫實射擊/動作遊戲 |
| **TCO 與隱性成本** | 需專職 15–40 人 Engine Team 長期維護工具與多平台 SDK, 前 12–18 個月幾乎無可玩內容產出 | Seat 授權費 + 特定高營收條款 (依版本政策); 多人連線與高階渲染需大量客製補強 | 超過特定營收門檻後收取 5% Gross Revenue Royalty; 團隊需克服 C++ 高學習曲線與巨大工具鏈 |
| **人才招聘與工具鏈** | 新人 Onboarding 需 3–6 個月, 完全靠內部文件與老兵帶人 | 全球人才供給最大, 快速組建 10–30 人團隊 | 資深 C++ Graphics/Network 工程師極度搶手且薪資高昂, 但 Tech Art 與關卡編輯器生態極強 |
| **Director 決策底線** | **除非擁有極明確的商業護城河與 5 年+ 預算, 否則絕不從零自研全功能 3D 引擎.** | 優先考慮開發速度, 行動端包體與跨端觸及率時選 Unity | 追求頂級視覺標竿且團隊具備 C++ 能力時選 Unreal |

### 3.3 多平台認證合規 (TRC/XR/Lotcheck) 與 Milestone Gating

主機平台商 (Sony TRC, Microsoft Xbox XR, Nintendo Lotcheck) 與行動雙平台對軟體品質有極嚴格的強制門檻, 任何一條未過都會直接退回送審並延誤全球發行窗口:

- **必考認證地雷**:
  1. **斷網與帳號切換**: 遊戲進行中拔掉網路線或切換使用者手把 Profile, 必須在數秒內優雅彈出提示並返回安全狀態, **絕對禁止 Crash 或存檔損壞**.
  2. **儲存空間與存檔原子性**: 存檔寫入中途斷電不可損毀現有進度 (Write Temp -> Flush -> Atomic Rename + Dual Backup Slot).
  3. **記憶體與休眠恢復**: Console 嚴格禁用未宣告的 Swap; 行動端切換背景 30 分鐘後切回 (Suspend/Resume) 須重新校驗 Server Session 與 Socket 重連.
  4. **散熱降頻 (Thermal Throttling)**: 手機在實戰測試 15 分鐘後 CPU/GPU 頻率會因降溫保護下降 30–40%, 設計時必須預留動態降解析度 (Dynamic Resolution Scaling) 與幀率檔位.

#### 工作室 Milestone Gating (關口審查標準)

1. **Prototype (概念驗證)**: 驗證"好不好玩"的核心循環, 允許 Dirty Code 與硬編碼, 禁止提前做跨服架構.
2. **Vertical Slice (垂直切片)**: 約 10–15 分鐘"達到最終發行品質"的單一完整關卡, 驗證 **全管線打通 (Art -> Engine -> Audio -> Network -> CI Build)** 與真實成本估算.
3. **Alpha (Feature Complete)**: 所有系統功能, 主線機制, 多人架構皆已可運作 (允許部分佔位美術), 停止新增核心系統.
4. **Beta (Content Complete & Hardening)**: 所有內容進場, 全面轉入 Perf / Memory / Soak Test / 封測壓測與 TRC/XR 預檢.
5. **Gold Master / Cert**: 鎖定 Branch, 通過平台認證並準備首日更新 (Day-1 Patch).
6. **LiveOps**: 進入季節更新, 線上熱修復, 經濟監控與玩家留存數據驅動迭代.

### 3.4 組織拓撲, 雲端單位成本與 AAA vs LiveOps 發行風險

- **組織拓撲設計 (30–100 人中型以上工作室典型配置)**:
  - **Feature Pods (跨職能小隊)**: 由 `Gameplay Eng + Client/UI Eng + Server Eng + Designer + QA` 組成, 對齊特定玩法模組 (如戰鬥 Pod, 社交經濟 Pod), 減少溝通摩擦.
  - **Platform / Shared Tech Teams (平台支援隊)**: 拆分為 `Engine & Graphics`, `Online Infrastructure & LiveOps`, `Tools & Build/CI` 三大橫向團隊, 透過 SLA 與 Internal SDK 賦能 Feature Pods.
  - **健康容量配額**: 任何 Sprint 都應保留 **15–20% 工程容量**給技術債償還, 工具自動化與效能優化, 避免 Beta 階段技術債集體爆破導致強制 Crunch.
- **AAA 買斷制 vs LiveOps 服務型發行風險管理**:
  - **AAA 買斷制**: 商業成敗高度集中於發售首 2 週的媒體評分 (Metacritic) 與首發穩定度 -> 重點投資在 Cert 零失誤, 全平台效能達標與單機存檔安全性.
  - **LiveOps / F2P 網遊**: 發行日只是第 1 天 -> 重點投資在 **開服排隊/限流/熔斷, 經濟複製緊急停機 (Kill Switch) 與回滾腳本, T+0 經濟帳本異常監控, 低成本 DGS Unit Economics (Cost per CCU-hour)** 與自動化灰度發布.

---

## 4. 面試與 Grill-Me 實戰題庫 (Q1 – Q14, 含評分規準)

每題標註適用職級, 核心模型答案與面試官評分標準 (Pass vs Strong Hire vs Red Flag).

### [Junior] Q1: 為什麼不應該在 `Update()` 裡面直接寫 `pos += speed * input`, 而要區分 FixedUpdate 與 Update?如果發生卡頓導致 `deltaTime` 變成 2 秒會怎樣?
- **參考答案**: `Update()` 隨渲染幀率浮動, 若沒有 `dt` 會導致高更新率螢幕跑更快; 即便乘了 `dt`, 在不同幀率下積分曲線 (如重力拋物線或碰撞邊界) 依然不完全一致, 且極大 `dt` (例如切換視窗或斷點回復 `dt = 2s`) 會讓物體單步位移超越牆體厚度引發 **穿牆 (Tunneling)**. 解法是使用 **Fixed Timestep Accumulator** (`FIXED_DT = 1/60s`) 進行模擬, 並在入口處對 `frameTime` 做上限 Clamp (`MAX_FRAME_DT = 0.25s`) 防範 **Spiral of Death**, 最後透過 `alpha = accumulator / FIXED_DT` 做渲染內插消除微抖動.
- **評分規準**:
  - Pass: 知道 FixedUpdate 用於物理與穩定步進, Update 用於渲染與輸入.
  - Strong Hire: 主動提出 `Spiral of Death`, Clamp 上限, Tunneling 與 `alpha` 渲染內插.
  - Red Flag: 認為 `Time.deltaTime` 可以解決一切物理差異.

### [Junior] Q2: 在 3D 遊戲中, 歐拉角 (Euler Angles) 為什麼會發生萬向鎖 (Gimbal Lock)?實作角色平順轉向時為什麼要用 Quaternion `Slerp/Nlerp`?
- **參考答案**: 歐拉角依序繞三個軸旋轉 (如 Y -> X -> Z), 當中間軸旋轉達 $\pm 90^\circ$ 時, 第一軸與第三軸會重合在同一個平面, 失去一個旋轉自由度 (即 Gimbal Lock), 造成轉向突變或異常抖動. Quaternion (四元數) 以四維超球面表示旋轉, 沒有奇異點且支援平滑插值. 實務上大量物件或短時間步長常用運算更快的 `NLERP` (線性插值後 Normalize), 僅在嚴格需要等角速度的鏡頭/動畫時用 `SLERP`, 且必須檢查兩四元數點積 `dot(q1, q2) < 0` 時取反以確保走最短路徑.
- **評分規準**:
  - Pass: 能解釋萬向鎖現象及四元數能避免此問題.
  - Strong Hire: 能說出 `NLERP` vs `SLERP` 的效能/等角速度取捨與 `dot < 0` 最短路徑陷阱.
  - Red Flag: 無法解釋為什麼不能直接對 `(pitch, yaw, roll)` 做線性內插.

### [Mid] Q3: 你接手一個 Unity/Unreal 戰場系統, 畫面中有 2,000 個敵人與子彈, 每幀幀時間飆到 45ms 且每隔 3 秒凍屏 100ms, 你如何系統化排查與優化?
- **參考答案**:
  1. **先量測再猜測 (Profile First)**: 使用 Unity Profiler / Unreal Insights 分離 CPU Main Thread, Render Thread 與 GPU 時間.
  2. **解決 3 秒凍屏 (GC Spike)**: 檢查 Profiler Memory/GC 軌, 幾乎必然是高頻率 `Instantiate/Destroy`, 字串拼接, LINQ 或裝箱 (Boxing) 產生大量 Garbage 觸發 GC Collect -> 改用 **Object Pool** 預分配與零配置寫法 (`NonAlloc` 物理 API).
  3. **壓低平均 45ms**:
     - 若是 **Render Thread / Draw Calls 過高**: 檢查動態合批失效原因, 改用 **GPU Instancing** 或 SRP Batcher 一次繪製同材質千個實例.
     - 若是 **CPU 遍歷邏輯與 Cache Miss**: 將散落的 OOP `Update()` 收斂至中央 Manager, 改以連續結構陣列 (Data-Oriented / SoA) + Unity Jobs/Burst 平行計算, 並對遠處敵人降頻 (LOD Tick, 如每 4 幀更新一次 AI).
- **評分規準**:
  - Pass: 提出用 Profiler 與 Object Pool 解決 GC, 以及 Instancing 降 Draw Call.
  - Strong Hire: 精準切分 CPU/Render/GPU 瓶頸, 提及 `NonAlloc` API, Cache Locality / SoA 與 AI Tick 分頻降載.
  - Red Flag: 還沒開 Profiler 就建議"換個更強的引擎或寫成多執行緒".

### [Mid] Q4: 行動端遊戲剛上線實機測試 10 分鐘後正常, 第 15 分鐘開始掉幀且記憶體持續爬升最終閃退 (OOM), 可能原因與資產管線解法?
- **參考答案**:
  - **第 15 分鐘掉幀 (Thermal Throttling)**: 手機在持續高負載 GPU/CPU 渲染下機身升溫觸發系統降頻 (降幅可達 30-40%), 造成原本剛好 60fps 的遊戲暴跌. 解法是在設定保留餘裕 (Headroom), 引入動態解析度縮放 (DRS) 與降低後期效果/Overdraw.
  - **記憶體持續爬升到 OOM**: 通常是資產生命週期管理不當, 例如 Addressables / AssetBundle `LoadAsset` 後未成對執行 `Release`, 或紋理使用了未壓縮 RGBA32 格式 (改用 **ASTC 4x4/6x6** 可節省 6-10 倍記憶體), 或是切換場景後 `RenderTexture`/Mesh 動態實體未銷毀. 需用 Memory Profiler 做 Snapshot Diff 比對兩次關卡切換後的殘留物件引用鏈.
- **評分規準**:
  - Pass: 知道資產未釋放造成 OOM, 並提到貼圖壓縮格式 (ASTC/ETC2).
  - Strong Hire: 準確辨識 15 分鐘掉幀為 **Thermal Throttling** 而非單純邏輯變慢, 並給出 Memory Snapshot Diff 排查法.
  - Red Flag: 誤以為只要呼叫 `GC.Collect()` 就能釋放原生紋理記憶體.

### [Senior] Q5: 比較 Forward Rendering, Deferred Rendering 與 Forward+ (Clustered) 管線, 在開放世界白天到夜晚多火把場景如何選型?
- **參考答案**: 開放世界夜晚包含大量動態火把光源, 傳統 **Forward** 每像素需迴圈計算過多光源 ($O(\text{Obj} \times \text{Lights})$) 會迅速 GPU Bound. 傳統 **Deferred** 雖可解耦光源數量, 但需要龐大 G-Buffer 頻寬且無法原生處理半透明物體 (水面/玻璃/植被) 與硬體 MSAA. 因此 PC/Console 現代開放世界推薦 **Forward+ (Clustered Forward)**: 先透過 Compute Shader 把視錐體切成 3D Clusters 剔除並指派每個格子內的有效光源清單, 再做單次 Forward Shading, 既能支援數百動態光源, 又保有 MSAA 與半透明一致性.
- **評分規準**:
  - Pass: 清楚說明 Deferred 的 G-Buffer 優勢與半透明限制.
  - Strong Hire: 提出 **Forward+ / Clustered** 的運作原理與在頻寬, MSAA, 透明物上的平衡取捨.
  - Red Flag: 無法區分 Deferred 與 Forward 在半透明渲染上的本質差異.

### [Senior] Q6: 設計一款快節奏多人 FPS 的移動與開槍同步架構, 如何同時做到"本機手感零延遲"與"高 Ping 玩家不被伺服器判定打空氣"?
- **參考答案**: 採用三大核心機制組合:
  1. **本機手感零延遲**: **Client-Side Prediction + Server Reconciliation**. 玩家按鍵後立即在客戶端預演移動並將 `(inputSeq, predictedState)` 存入 Ring Buffer; 收到伺服器權威回傳 `(lastAckSeq, authPos)` 時比對, 若不一致則將角色拉回 `authPos` 並重播 `lastAckSeq` 之後所有未確認輸入.
  2. **遠端敵人平滑顯示**: **Snapshot Interpolation**, 故意延遲約 `100ms` (2-3 個 Snapshot) 在前後兩個伺服器快照間內插, 消除抖動.
  3. **開槍判定公平性**: **Server-Side Lag Compensation (Hitbox Rewind)**. 伺服器保留過去 `~250ms` 世界所有玩家的 Hitbox 歷史位置, 當 A 開槍封包到達時依 `A 的開槍時間戳 - 插值延遲` 將所有目標倒帶回該瞬間執行射線判定. 同時對最大回溯視窗設上限 (如 200ms) 防範超高 Ping 玩家造成"進掩體後還被穿牆擊殺"的惡劣體驗.
  4. 傳輸層使用 **Reliable UDP / QUIC**, 移動快照走 Unreliable Sequenced, 開槍與結算事件走 Reliable Ordered.
- **評分規準**:
  - Pass: 講出 Prediction, Reconciliation, Interpolation 與 UDP.
  - Strong Hire: 完整串接 Lag Compensation 倒帶時間公式與最大回溯視窗上限 (防掩體後被殺) 的產品體驗取捨.
  - Red Flag: 提議使用 TCP 或讓客戶端直接發送 `HitPlayer(B)` 給伺服器信任.

### [Senior] Q7: 如何設計一個防刷, 防複製 (Item Duplication) 的多人遊戲跨服交易行 / 經濟系統?(對位 Resume 遷移題)
- **參考答案**:
  1. **全權威伺服器與狀態機原子性**: 所有交易狀態躍遷 (`LISTED -> LOCKED -> SETTLED`) 只能在交易伺服器執行, 客戶端僅發送意圖.
  2. **冪等鍵與樂觀鎖 (CAS)**: 每個交易動作綁定唯一 `tx_id`, 資料庫扣款與道具轉移在單一 ACID Transaction 或 `Transactional Outbox` 完成, 嚴格以 `WHERE item_id=? AND owner_id=? AND version=?` 防止跨伺服器併發雙重發貨 (Double Spend / Dupe).
  3. **故障域隔離與自動化對帳**: 若發生跨區服或商城-對局服異常斷線 (如某服剛買入但對局服未存檔回滾), 嚴禁在遊戲服自動"重試補發", 必須強制透過 **T+0 準即時流式流水對帳 + T+1 全量檢查** 比對"總貨幣/稀有道具發行量 vs 全服玩家背包總量", 發現異常立即自動凍結相關帳號交易並發 P0 告警.
- **評分規準**:
  - Pass: 知道伺服器端交易, Transaction 與冪等設計.
  - Strong Hire: 能結合 `CAS + Outbox + T+0/T+1 總量守恆對帳 + 隔離未知態防複製`, 邏輯嚴密無死角.
  - Red Flag: 把道具存在 Client 本地或容許兩個無鎖服務分別先扣錢再異步發道具.

### [Staff] Q8: 設計支援 100 人同場 Battle Royale 的伺服器興趣管理 (Interest Management) 與 Agones DGS 編排架構, 如何在開服百萬人突波下兼顧延遲與雲端成本?
- **參考答案**:
  1. **頻寬與 CPU 控制 (Interest Management)**: 100 人若全量兩兩同步是 $O(N^2)$ 頻寬爆炸. 伺服器使用 **Spatial Grid / Quadtree** 劃分地圖, 僅高頻 (30Hz) 同步玩家半徑 150m 內可見敵人, 中距離 (150-500m) 降頻為 5Hz 且省略細節動畫資料, 超出視距則完全剔除 (並防止透視掛取得全圖資訊); 同時依距離與網路擁塞動態調整量化位元數 (Bit-packing / Delta Compression).
  2. **Agones K8s 編排**: 使用 `Fleet` 搭配 `Packed` 調度將對局塞滿單機減少碎片節點; `FleetAutoscaler (Buffer 15-20%)` 維持 Ready Warm Pool 使配對進房 < 500ms; 對局開始呼叫 `Allocate()` 保護容器不被縮容中斷.
  3. **開服突波防線**: 入口大廳前設置 **Login Queue + Token Bucket**, 嚴格控制每秒進入配對與資料庫連線數, 確保系統在容量上限內線性運作不雪崩.
- **評分規準**:
  - Pass: 提到空間分區同步與 K8s/Agones 自動擴縮.
  - Strong Hire: 量化 $O(N^2)$ 頻寬分層策略, Agones `Packed` + `Allocate()` 生命週期保護與入口 Queuing 反雪崩設計.
  - Red Flag: 讓 100 人對局走無狀態 HTTP 輪詢或用無保護的 K8s Deployment 跑 DGS (縮容直接殺掉正在打決賽圈的房間).

### [Staff] Q9: 當美術與企劃在 Beta 前 3 個月要求新增"即時動態天氣 + 破壞建築系統", 你如何以 Staff Engineer 身分做技術評估與推動決策?
- **參考答案**:
  1. **不直接情緒性說"做不到", 而是先拆解量化代價**: 針對既定 Frame/Memory/Network 預算給出具體影響 — 破壞系統會讓物理物件與 NavMesh 重算暴增並增加網路狀態同步頻寬; 動態天氣會衝擊 Shadow/Shader 變體數量與低階機 VRAM.
  2. **提出分級替代方案 (Options & Trade-offs)**:
     - 方案 A (全量真實破壞): 需重寫部分物理與網路同步, Milestone 至少延後 8 週且低階機無法達 30fps (不建議).
     - 方案 B (預烘焙破壞碎片 + 有限區域 + 客戶端純視覺天氣粒子): 在不改動 NavMesh 核心與伺服器頻寬前提下, 2 週內可安全交付 80% 的玩家體感.
  3. **拉齊決策者 (Director / Producer / Design Lead)**: 攤開"如期上市 vs 砍除其他系統 vs 採用方案 B"三條路線簽字確認, 並把結果轉化為明確的 Milestone Budget 條款.
- **評分規準**:
  - Pass: 能評估效能與排程風險並與企劃溝通.
  - Strong Hire: 以量化預算說話並提出"保留 80% 體感但技術成本減 80%"的工程折衷方案.
  - Red Flag: 一口答應然後逼團隊加班 Hardcode, 或直接強硬拒絕不提供替代路線.

### [Principal / EM] Q10: 工作室準備立項一款跨平台 (PC + Console + Mobile) 中大型多人動作遊戲, 你會如何決定引擎選型 (Custom Engine vs Unity vs Unreal 5)?
- **參考答案**: 以商業目標, 團隊基因與平台上限為三維矩陣評估:
  - **為何排除 Custom Engine**: 從零打造支援 PC/PS5/Xbox/Switch/iOS/Android 的渲染器, 物理與工具鏈至少需 20+ 名資深引擎工程師耗時 18-24 個月, 除非工作室已有成熟自研底座, 否則 TCO 與發行時程風險完全不可控.
  - **Unity vs Unreal 5 取捨**:
    - 若產品**主戰場為 Mobile (佔 70%+ 營收)** 且目標 4GB RAM 機型流暢運行 + 輕量化包體與快迭代 -> 優先選 **Unity (URP)**, 並投入資深線上團隊補齊自建/第三方 Netcode 與後端對接.
    - 若產品**主戰場為 PC/Console 次世代寫實畫質**, 重度依賴高品質動畫/光影且團隊能負擔高階 C++ 招聘成本 -> 選 **Unreal 5**, 並嚴格關閉吃重行動端效能的特性 (如行動版禁用 Lumen/Nanite 走降級渲染路徑), 同時將 UE 5% Royalty 納入商業模型計算.
- **評分規準**:
  - Pass: 能列舉兩大商業引擎與自研引擎的優缺點.
  - Strong Hire: 從 **TCO, 招聘市場, 多平台最低硬體包體與營收版稅** 等商業維度收斂結論, 而非個人技術偏好.
  - Red Flag: 只因為"我比較熟 C++"或"自研最可控"就主張為單一新專案自研全套 3D 引擎.

### [Principal / EM] Q11: 作為 Engineering Manager, 團隊剛完成 Vertical Slice 但累積了大量技術債, Producer 急著要衝 Alpha 功能, 你如何分配團隊容量與組織結構?
- **參考答案**:
  1. **組織調整**: 將工程師切分為 **Feature Pods** (對齊戰鬥, 社交等對外交付) 與 **Core/Tools 組** (維護建置管線, 框架穩定), 避免所有人都陷進緊急修 Bug 導致工具全面癱瘓.
  2. **容量契約化 (Capacity Allocation)**: 與 Producer 達成書面共識 — 每個 Sprint 固定保留 **15-20% 工程容量**處理影響 Alpha 產出效率的"阻塞型技術債"(例如建置時間過長, 無自動化測試導致改 A 壞 B, 明顯記憶體洩漏), 至於非阻塞的美化性重構則延後.
  3. **用開發效率指標說服商業端**: 量化說明"今天花 1 週縮短 Cook Time 從 25 分鐘到 4 分鐘, 在未來 Alpha/Beta 階段為全工作室 40 名人員省下的工時遠超過延遲的 1 週".
- **評分規準**:
  - Pass: 知道要向 Producer 爭取技術債時間.
  - Strong Hire: 區分"阻塞產線的債 vs 純潔癖重構", 提出 15-20% 固定配額與可量化的 ROI (如 Build Time / Bug 迴歸率).
  - Red Flag: 偷偷讓工程師在沒有告知 Producer 的情況下自己重構導致 Milestone 跳票.

### [Director] Q12: 遊戲即將於全球 PC / Console / Mobile 同步上線 LiveOps 營運, 作為 Director of Engineering, 你如何建立發行前 30 天的技術風險盤點與上線日災難止損機制?
- **參考答案**:
  1. **發行前 30 天 Gate Checklist**:
     - **Cert 預檢清零**: 確認 Sony TRC / Xbox XR / Nintendo Lotcheck 關聯項目 (斷網/手把拔除/存檔損毀保護/隱私合規) 全數綠燈.
     - **全鏈路 2x–3x 影子壓測**: 包含 Login Auth, Matchmaking, DGS Fleet 擴容速度與商城經濟 DB, 演練單一可用區故障 (AZ Failover).
     - **Crash Symbolication 與灰度開關就緒**: 確認所有發布版本符號表已上傳, 關鍵活動與高風險新機制皆包在 Remote Feature Flag 內.
  2. **上線日 War Room 與三級止損協議 (Runbook)**:
     - **Level 1 (流量超預期)**: 啟動大廳動態排隊佇列與非核心社交/排行榜功能降級 (Load Shedding), 保住核心登入與對局.
     - **Level 2 (高危險經濟/複製漏洞)**: 觸發 **Kill Switch** 秒級關閉拍賣行/玩家交易/特定活動入口, 同時依據流水對帳鎖定涉事帳號, 不關停全服也能止血.
     - **Level 3 (P0 資料損毀或大規模崩潰)**: 執行灰度回退 (Hotfix Rollback) 或緊急停機維護公告, 依事前演練的 RPO/RTO 還原點復原.
- **評分規準**:
  - Pass: 提到壓測, 監控 War Room 與緊急回滾方案.
  - Strong Hire: 建立"機能分級降級, 經濟 Kill Switch 單點止血, Cert 合規與組織溝通 SOP"的系統性商業風險治理體系.
  - Red Flag: 認為"上線那天看 Grafana 隨機應變, 有 Bug 再緊急發包重編上傳".

### [Resume 遷移題] Q13: 你過去做的是高併發金融錢包資料層 (ByteDance 5M QPS) 與 GPU 排程 (TSMC), 這兩項經驗如何真正落地解決遊戲工程的痛點?有哪些不可直接套用的地方?
- **參考答案**:
  - **可直接遷移**:
    1. **錢包 5M QPS 分片與一致性 -> 遊戲經濟帳本與玩家核心資料**: 按 `user_id` 分片, 熱點帳號拆解 (如大公會倉庫/拍賣行熱點訂單改用 `order_id` 分片), CAS + Transactional Outbox + T+0/T+1 對帳直接根治遊戲最致命的"虛寶複製與雙重扣款"問題, 跨 DC 容災架構則對應全球多區服營運.
    2. **TSMC GPU Bin-Packing 排程 -> DGS (Agones) 遊戲伺服器調度**: 同樣是在有限運算節點池內緊密裝箱執行任務, 維持高利用率並預留突波緩衝 (`Buffer` 策略), 降低單玩家每小時伺服器成本.
  - **不可直接套用的差異 (Honest Gap)**: 遊戲實戰對局 (Dedicated Game Server) 是 **Stateful 且無法隨意重試/重啟的長連線 UDP 狀態機**, 延遲要求在 16-33ms 幀預算內, 不能像無狀態 HTTP RPC 一樣靠重試或跨 DC 同步等待; Client 端更有 3D 渲染管線, Shader 與硬體記憶體限制, 這些屬於需要刻意補齊與依賴專業 Client/Engine Lead 協作的領域.
- **評分規準**:
  - Pass: 能說出分片, 冪等與資源調度的相似性.
  - Strong Hire: **主動點出"Stateless 錢包 RPC vs Stateful UDP 遊戲房"的本質邊界差異**, 展現高階工程師對技術邊界的誠實與判斷力.
  - Red Flag: 認為"遊戲後端就跟一般電商/支付網站一模一樣"或過度吹噓自己懂 3D 引擎底層.

### [Resume 遷移題] Q14: 履歷中你在 Gamesofa 做過棋牌遊戲與 BI 管線, 也在 Change Healthcare 帶過 5 人團隊並建置共用框架, 若要從這個基準往"多人線上遊戲 Staff / Online Tech Lead"發展, 你前 90 天會怎麼做?
- **參考答案**:
  1. **前 30 天 (對齊底層與現況盤點)**: 快速熟悉團隊現有遊戲引擎與線上協定 (例如 Unity Client + Go/C++ DGS + Agones), 梳理目前線上最大痛點 (斷線重連率, DGS 成本, 開服排隊瓶頸, 經濟漏洞或 CI 建置速度), 建立端到端 Frame-to-Server Telemetry 可觀測性.
  2. **31-60 天 (輸出現有強項 Quick Win)**: 將過去在錢包與平台治理的強項落地 — 例如收斂混亂的商城/背包狀態機為冪等 CAS 介面, 統一跨微服務的 Shared SDK / EventBus 與 CI 壓測基線, 讓團隊立刻感受到平台穩定度與開發速度提升.
  3. **61-90 天 (架構藍圖與跨職能賦能)**: 與 Client/Gameplay Lead 協同制定下一個里程碑的負載預算與異常止損機制 (Kill Switch / Graceful Drain), 同時補齊自己對 Client Prediction / 資產熱更管線的實務參與, 成為串接 Client, Server 與 LiveOps 商業營運的關鍵技術橋樑.
- **評分規準**:
  - Pass: 有系統性的 30-60-90 天 Onboarding 節奏.
  - Strong Hire: 精準發揮自己既有的分散式高併發與 Shared SDK 優勢解決遊戲後端痛點, 同時誠實並主動與 Client/Engine 領域專家形成互補聯盟.
  - Red Flag: 剛入職 30 天就推翻所有現有引擎或強推全套過重微服務架構卻無視遊戲里程碑節奏.
