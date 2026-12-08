# N 台伺服器請求分派最小耗時 (Server Request Scheduling)

## 1. 問題描述 (Problem Statement)

有 $N$ 台伺服器（編號 $0$ 至 $N-1$）並行處理一系列請求（Requests）。
每個請求有一個目標值，代表該請求專屬的伺服器 ID（Preferred Server ID）。

- **專屬伺服器處理 (Native Processing)**：若由該請求指定的專屬伺服器處理，耗時 **1 單位時間** (1 time unit)。
- **其他伺服器處理 (Foreign Processing)**：若由非指定的其他任意伺服器處理，耗時 **2 單位時間** (2 time units)。
- **並行處理 (Parallel Execution)**：所有伺服器在同一時間可各自並行處理請求，同一時間單一台伺服器僅能處理一個請求。

> **題源關聯 (Reference)**：本題同 Codeforces 1701C (Schedule Management) 以及 Visa OA 考題。在 repo 中已有生產級完整題解與驗證模組：[`coding/medium/visa/minimum_server_processing_time`](file:///Users/shuk/projects/research/coding/medium/visa/minimum_server_processing_time/README.md)。

**目標**：計算完成所有請求所需的**最小總時間 (Minimum Total Time)**。

---

## 2. 範例與直覺拆解 (Example Walkthrough)

### 範例情境

- 伺服器數量 $N = 2$
- 請求佇列 `requests = [0, 0, 0, 0]`（共 4 個專屬伺服器 0 的請求）

### 方案對比

1. **完全不轉發**：
    - 伺服器 0 處理全部 4 個專屬請求：耗時 $4 \times 1 = 4$
    - 伺服器 1 閒置：耗時 $0$
    - 總完成時間：$\max(4, 0) = 4$

2. **轉發 1 個請求至伺服器 1**：
    - 伺服器 0 處理 3 個專屬請求：耗時 $3 \times 1 = 3$
    - 伺服器 1 處理 1 個外來請求：耗時 $1 \times 2 = 2$
    - 總完成時間：$\max(3, 2) = 3$

3. **轉發 2 個請求至伺服器 1**：
    - 伺服器 0 處理 2 個專屬請求：耗時 $2 \times 1 = 2$
    - 伺服器 1 處理 2 個外來請求：耗時 $2 \times 2 = 4$
    - 總完成時間：$\max(2, 4) = 4$

最佳最小時間為 **3 單位時間**。

```mermaid
gantt
    title 最佳排程甘特圖 (總耗時 = 3)
    dateFormat X
    axisFormat %s
    section Server 0
    專屬請求 #1 :0, 1
    專屬請求 #2 :1, 2
    專屬請求 #3 :2, 3
    section Server 1
    外來請求 #4 :0, 2
    閒置 :2, 3
```

---

## 3. 核心演算法：二分搜尋答案 (Binary Search on Answer)

### 3.1 單調性 (Monotonicity)

設判定函式 $f(T)$ 代表：「在上限時間 $T$ 內，是否足以處理完全部請求？」

- 若給定時間 $T$ 可以完成所有請求，則對於任何 $T' > T$ 也必定可以完成。
- 若時間 $T$ 無法完成所有請求，則對於任何 $T'' < T$ 更不可能完成。

此函數具備嚴格的**單調遞增性**，因此問題可透過**二分搜尋 (Binary Search)** 在解答空間內迅速收斂。

### 3.2 搜尋範圍 (Search Space)

- **下界 (Lower Bound)**：$\text{low} = 1$（若請求總數 $M > 0$）
- **上界 (Upper Bound)**：$\text{high} = M$（完全不轉發時，最大負載為 $\max(\text{freq}[i]) \le M$，因此 $T = M$ 必定可行）

### 3.3 判定函式邏輯 (Feasibility Check)

給定候選時間 $T$，統計每台伺服器 $i$（原本專屬請求數為 $\text{freq}[i]$）的處理能力：

1. **若 $\text{freq}[i] \le T$（伺服器負載較輕）**：
    - 該伺服器具備充裕時間處理完自身所有專屬請求，耗時 $\text{freq}[i]$。
    - 剩餘可用時間：$T - \text{freq}[i]$。
    - 每處理 1 個外來請求需消耗 2 單位時間，因此該伺服器最多可額外分擔：
      $$\text{extra}[i] = \left\lfloor \frac{T - \text{freq}[i]}{2} \right\rfloor$$

2. **若 $\text{freq}[i] > T$（伺服器負載超載）**：
    - 該伺服器在時間 $T$ 內最多只能處理 $T$ 個自身專屬請求。
    - 剩餘無法在時間內完成的專屬請求必須交由其他伺服器處理：
      $$\text{deficit}[i] = \text{freq}[i] - T$$

3. **可行性判斷準則**：
   只要所有空閒伺服器的**額外承載總量**大於等於超載伺服器的**溢出請求總量**，即判定時間 $T$ 合法：
   $$\sum_{i=0}^{N-1} \text{extra}[i] \ge \sum_{i=0}^{N-1} \text{deficit}[i]$$

也可以直接計算所有伺服器在時間 $T$ 內能夠完成的最大請求總量：
$$\text{TotalProcessed}(T) = \sum_{i=0}^{N-1} \left( \min(\text{freq}[i], T) + \left\lfloor \frac{\max(0, T - \text{freq}[i])}{2} \right\rfloor \right)$$
若 $\text{TotalProcessed}(T) \ge M$，則時間 $T$ 可行。

```mermaid
flowchart TD
    Start["開始二分搜尋 [low = 1, high = M]"] --> CalcMid["mid = low + (high - low) / 2"]
    CalcMid --> Check["計算每台伺服器處理上限總和 TotalProcessed(mid)"]
    Check --> Condition{"TotalProcessed(mid) >= M ?"}
    Condition -- 是 (可行) --> UpdateAns["記錄 ans = mid, high = mid - 1 (嘗試更小時間)"]
    Condition -- 否 (超時) --> ShiftRight["low = mid + 1 (需更多時間)"]
    UpdateAns --> CheckRange{"low <= high ?"}
    ShiftRight --> CheckRange
    CheckRange -- 是 --> CalcMid
    CheckRange -- 否 --> End["返回 ans (最小耗時)"]
```

---

## 4. 雙 Heap 貪心平衡 (Heap Balancing Approach)

實作於 `server_process_heap.go`（`MinTimeHeap`），堆積型別於 `server_load_heap.go`（`loadHeap`）。

### 4.1 轉移機制

- 從負載最高的伺服器移走 1 個專屬請求：該伺服器負載減少 1。
- 將該請求指派給負載最低的伺服器：該伺服器負載增加 2。
- 僅當 $\text{load}_{\max} - \text{load}_{\min} > 2$ 時，轉移才會降低最大耗時；否則回傳目前最大負載。
- 同負載時，最大堆優先選擇仍有專屬請求可轉出的伺服器；若最高負載伺服器已無專屬請求，停止轉移（防護條件，隨機驗證中從未觸發）。

### 4.2 狀態一致性 (Lazy Deletion)

最大堆與最小堆必須描述`同一組`伺服器負載，否則一邊看得到扣減、另一邊看得到增加，兩者各自偏離真實狀態。

- 唯一真實狀態為 `loads[]`、`natives[]` 與每台伺服器的 `versions[]`。
- 每次轉移後，兩台伺服器的 version 遞增，並把新快照同時推入兩個堆積。
- 彈出時若快照 version 落後於該伺服器目前 version，即為過期快照並略過。

```mermaid
flowchart TD
    Init["每台伺服器推入快照 (version = 1) 至 maxH 與 minH"] --> Pop["彈出 maxH 與 minH 中 version 最新的快照: busiest / idlest"]
    Pop --> Gap{"busiest.load - idlest.load > 2 且 busiest 仍有專屬請求?"}
    Gap -- 否 --> Done["回傳 busiest.load"]
    Gap -- 是 --> Move["loads[busiest] -= 1, natives[busiest] -= 1, loads[idlest] += 2"]
    Move --> Push["兩台 version 遞增, 新快照推入兩個堆積"]
    Push --> Pop
```

### 4.3 與二分搜尋的比較

1. **正確性依據**：二分搜尋有單調性證明；貪心轉移的最佳性沒有形式證明，以 `server_process_test.go` 的窮舉（3 台、每台 0–15 個請求）與隨機測試（1–10 台、0–79 個請求、10 萬組）比對二分搜尋結果作為驗證。
2. **時間複雜度較高**：每次僅轉移 1 個請求，最壞需 $O(M)$ 次轉移，每次堆積操作 $O(\log N)$（含過期快照共 $O(N + M)$ 筆），總計 $O((N + M) \log (N + M))$。$M$ 達 $10^5 \sim 10^9$ 時容易超時。
3. **二分搜尋優勢**：只依賴頻率統計，單次判定 $O(N)$，總計 $O(N \log M)$。

---

## 5. Go 程式碼實作 (Implementation)

程式碼以 repo 內檔案為準，本文不重複貼上以避免漂移：

| 檔案 | 內容 |
| :--- | :--- |
| `server_process.go` | `NewServerProcess(serverCount, requests) (ServerProcess, error)`：統計頻率；`serverCount < 0` 或請求 ID 不在 $[0, N)$ 時回傳 error |
| `server_process_binary_search.go` | `(*ServerProcess).MinTime()`：二分搜尋答案，範圍 $[1, M]$ |
| `server_process_heap.go` | `(*ServerProcess).MinTimeHeap()`：雙堆積貪心平衡 |
| `server_load_heap.go` | `loadHeap`：注入比較函式的快照堆積，供最大堆與最小堆共用 |
| `server_process_test.go` | table-driven 案例、非法輸入、窮舉與隨機一致性測試 |

---

## 6. 複雜度分析 (Complexity Analysis)

| 演算法                                | 時間複雜度 (Time)              | 空間複雜度 (Space) | 說明                                   |
| :------------------------------------ | :----------------------------- | :----------------- | :------------------------------------- |
| **二分搜尋 (Binary Search)**          | $O(N \log M)$                  | $O(N)$             | 推薦解法，有單調性證明，效率最佳       |
| **Heap 貪心轉移 (Greedy Simulation)** | $O((N + M) \log (N + M))$      | $O(N + M)$         | 逐步模擬，正確性以對照二分搜尋測試驗證 |
