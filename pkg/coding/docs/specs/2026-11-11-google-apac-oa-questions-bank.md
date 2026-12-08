# Google 新加坡與台灣工程團隊 Coding OA 高頻題庫 (20 題精選)

- 日期：2026-11-11
- 區域：Google Singapore (APAC HQ) & Google Taiwan (Taipei / New Taipei Engineering Hub)
- 評測模式：Google Online Challenge (GOC) / HackerRank / CodeSignal / In-house OA
- 難度分佈：Easy (3 題) / Medium (13 題) / Hard (4 題)

---

## 1. 題型分佈與技術雷達圖 (Topic Radar & Matrix)

```mermaid
pie title 20 題 Google OA 核心領域分佈
    "動態規劃 (Dynamic Programming / Knapsack / State DP)" : 5
    "圖論與拓撲 (Graph / DAG / Shortest Path / Tree)" : 4
    "雙指針與滑動窗口 (Sliding Window / Two Pointers)" : 3
    "貪心法與掃描線 (Greedy / Sweep-line)" : 3
    "陣列與字串模擬 (Simulation / Math / String)" : 3
    "進階資料結構 (DSU / Monotonic Stack / Heap)" : 2
```

| 編號 | 題名 (Question)                                                         | 主考區域      | 難度   | 核心演算法 / 資料結構                                 | 最佳時間複雜度              | 最佳空間複雜度         | LeetCode 原型 / 相似題 |
| :--- | :---------------------------------------------------------------------- | :------------ | :----- | :---------------------------------------------------- | :-------------------------- | :--------------------- | :--------------------- |
| 01   | **[Graph / BFS]** **Delayed Projects**                                  | Singapore     | Medium | Kahn's Algorithm (Topological Sort / DAG)             | $O(V + E)$                  | $O(V + E)$             | LC 210 / LC 2050       |
| 02   | **[DP]** **Relative Sort**                                              | Singapore     | Medium | State Transition DP (Keep vs Swap)                    | $O(N)$                      | $O(1)$                 | LC 801                 |
| 03   | **[DSU]** **GCD Sort of an Array**                                      | Singapore     | Hard   | Prime Factorization + Disjoint Set Union (DSU)        | $O(N\sqrt{M} + N\log N)$    | $O(M + N)$             | LC 1998                |
| 04   | **[Greedy]** **Min Amplitude after 3 Modifications**                    | Taiwan / SG   | Medium | Extremum Scanning / Priority Queue (Top 4 / Bottom 4) | $O(N)$                      | $O(1)$                 | LC 1509                |
| 05   | **[Greedy]** **Maximum 24-Hour Time**                                   | Taiwan        | Easy   | Greedy String Parsing & Lookahead Constraints         | $O(1)$                      | $O(1)$                 | LC 1736                |
| 06   | **[Hash / Simulation]** **Most Booked Hotel Room**                      | Taiwan        | Easy   | Hash Frequency Counting + Lexicographical Tie-break   | $O(N \cdot L)$              | $O(U \cdot L)$         | LC 2402 簡化變體       |
| 07   | **[Simulation]** **Watering Plants Across River**                       | Singapore     | Medium | Linear Array Simulation & Greedy Refill               | $O(N)$                      | $O(1)$                 | LC 2079 / LC 2105      |
| 08   | **[DP]** **Min Abs Difference of Server Loads**                         | Singapore     | Medium | 0/1 Knapsack DP / Subset Sum Optimization             | $O(N \cdot S)$              | $O(S)$                 | LC 1049 / LC 416       |
| 09   | **[DP / LIS]** **Decreasing Subsequences Partitions**                   | Taiwan        | Medium | Dilworth's Theorem + Patience Sorting (LIS)           | $O(N \log N)$               | $O(N)$                 | LC 300 雙偶對偶題      |
| 10   | **[Sliding Window]** **Ways to Split String into Good Substrings**      | Singapore     | Medium | Prefix / Suffix Distinct Element Hashing              | $O(N)$                      | $O(\Sigma)$            | LC 1525                |
| 11   | **[Binary Search]** **Compare Strings by Smallest Char Frequency**      | Taiwan        | Medium | Frequency Counter + Binary Search (bisect_right)      | $O((Q+W)L + Q\log W)$       | $O(W)$                 | LC 1170                |
| 12   | **[Tree / BFS]** **Maximum Level Sum of a Binary Tree**                 | Taiwan / SG   | Medium | Breadth-First Search (Queue Level-order)              | $O(N)$                      | $O(W)$                 | LC 1161                |
| 13   | **[Sliding Window / Greedy]** **Largest Subarray Length K**             | Singapore     | Easy   | Constrained Sliding Window / Max Element Lookup       | $O(N)$                      | $O(1)$                 | LC 1852 變體           |
| 14   | **[Sliding Window]** **Fruit Into Baskets (Max Strawberries)**          | Taiwan        | Medium | Sliding Window with at most 2 Distinct Types          | $O(N)$                      | $O(1)$                 | LC 904                 |
| 15   | **[DP / Combinatorics]** **Special Subsequence with Max Frequency Sum** | Singapore     | Hard   | Frequency Map + Greedy Selection + Combinatorics      | $O(N + \Sigma \log \Sigma)$ | $O(\Sigma)$            | HackerEarth Google OA  |
| 16   | **[Graph / MST]** **Server Spanning Network (Min Cost to Connect)**     | Taiwan        | Medium | Minimum Spanning Tree (Kruskal with DSU / Prim)       | $O(E \log E)$               | $O(V + E)$             | LC 1584 / LC 1135      |
| 17   | **[Sweep-line / Heap]** **Meeting Rooms II (Resource Scheduler)**       | Singapore     | Medium | Min-Heap / Two-Pointer Sweep-line                     | $O(N \log N)$               | $O(N)$                 | LC 253                 |
| 18   | **[Monotonic Stack]** **Car Fleet Collision Simulation**                | Taiwan        | Medium | Monotonic Stack / Position Sorting + Arrival Time     | $O(N \log N)$               | $O(N)$                 | LC 853                 |
| 19   | **[Graph / BFS]** **Shortest Path with Obstacle Elimination**           | Singapore     | Hard   | 3D State BFS `(row, col, remaining_k)`                | $O(M \cdot N \cdot K)$      | $O(M \cdot N \cdot K)$ | LC 1293                |
| 20   | **[DP]** **Sentence Screen Fitting**                                    | Taiwan / APAC | Hard   | Jump DP / Row Prefix Word Packing                     | $O(N \cdot C + R)$          | $O(N)$                 | LC 418                 |

---

## 2. 題目詳細分析與架構拆解 (Detailed Specifications)

### 01. [Graph / BFS] Delayed Projects (專案依賴與延遲排程)

- **主考地點**：Google Singapore (Software Engineer / New Grad OA)
- **題目描述**：給定一組專案集合，專案間存在單向依賴關係（如 `[A, B]` 代表專案 A 依賴專案 B，B 必須先完成）。另外給定一個初始延遲的專案名單 `delayed`。若前置專案延遲，所有直接或間接依賴它的下游專案皆會延遲。求所有最終被延遲的專案列表（依字典序排序），若有循環依賴則回報異常。
- **限制條件**：專案數 $V \le 10^4$，依賴邊數 $E \le 5 \times 10^4$。
- **核心解法**：
    1. 建立正向依賴圖（$B \to A$，即前置專案指向依賴它的下游專案）。
    2. 將所有初始 `delayed` 專案放入佇列 (FIFO Queue)，透過 BFS / DFS 廣度遍歷所有可達節點。
    3. 使用 HashSet 記錄已受影響專案，最終將集合轉為陣列並進行字元排序。
- **複雜度**：時間 $O(V + E + V \log V)$，空間 $O(V + E)$。
- **陷阱**：存在孤立無依賴節點、自環或重複依賴邊；需注意依賴方向別反向建圖。

---

### 02. [DP] Relative Sort / Minimum Swaps to Make Sequences Increasing (嚴格遞增最小交換次數)

- **主考地點**：Google Singapore (STEP Intern & Full-Time SWE OA)
- **題目描述**：給定長度皆為 $N$ 的兩個整數陣列 `A` 和 `B`。在任意位置 $i$（$0 \le i < N$），可選擇交換 `A[i]` 與 `B[i]`。求使 `A` 與 `B` 兩陣列同時呈現**嚴格遞增**所需的最小交換次數。題目保證必定有解。
- **限制條件**：$2 \le N \le 10^5$，$0 \le A[i], B[i] \le 10^9$。
- **核心解法**：
  狀態機動態規劃 (State Transition DP)，維護兩個滾動變數：
    - `keep`: 當前位置 $i$ 不交換時，前 $i$ 項達成嚴格遞增的最小次數。
    - `swap`: 當前位置 $i$ 執行交換時，前 $i$ 項達成嚴格遞增的最小次數。
      每個位置 $i$ 檢查兩種合法條件：
    - 自身有序：$A[i] > A[i-1]$ 且 $B[i] > B[i-1]$。
    - 交叉有序：$A[i] > B[i-1]$ 且 $B[i] > A[i-1]$。
- **複雜度**：時間 $O(N)$，空間 $O(1)$。
- **陷阱**：同時滿足自身有序與交叉有序時，狀態轉移需取兩者取極小值，不可貪心單方面判定。

---

### 03. [DSU] GCD Sort of an Array (最大公因數連通分量排序)

- **主考地點**：Google Singapore (APAC GOC)
- **題目描述**：給定整數陣列 `nums`，若兩相異索引位置滿足 $\gcd(\text{nums}[i], \text{nums}[j]) > 1$，則可任意交換這兩個元素。詢問是否能透過任意次合法交換，將 `nums` 重組成非遞減排序？
- **限制條件**：$N \le 3 \times 10^4$，$nums[i] \le 10^5$。
- **核心解法**：
    1. 交換具有傳遞性：若 A 與 B 可交換，B 與 C 可交換，則 A、B、C 屬於同一個連通分量。
    2. 使用質數笑法 (Sieve of Eratosthenes) 預處理質因數，對每個數字與其所有質因數進行 Union-Find (DSU) 連通合併。
    3. 將原陣列拷貝排序為 `sorted_nums`。
    4. 遍歷比對：若某位置 $i$ 上，$\text{Find}(\text{nums}[i]) \ne \text{Find}(\text{sorted\_nums}[i])$，代表該數字無法移至正確位置，回傳 `false`。
- **複雜度**：時間 $O(N \sqrt{M} + N \log N)$（$M$ 為數值上限），空間 $O(M + N)$。
- **陷阱**：兩兩求 GCD 會超時 ($O(N^2)$)，必須透過質因數作為中繼節點進行 DSU 合併。

---

### 04. [Greedy] Min Amplitude after 3 Modifications (修改至多三次的最小極差)

- **主考地點**：Google Taiwan (Taipei Engineering Hub) / Google Singapore
- **題目描述**：給定整數陣列 `nums`，每次操作可將任意元素變更為任意整數值。求在至多執行 3 次操作後，陣列最大值與最小值的差值（Amplitude）最小可為多少？
- **限制條件**：$1 \le N \le 10^5$，數值範圍 $[-10^9, 10^9]$。
- **核心解法**：
    1. 若 $N \le 4$，直接將所有數字修改為同一個數，極差為 0。
    2. 若 $N > 4$，修改 3 個數字必定是將極大值改小或極小值改大。因此等價於「在已排序陣列中刪除 3 個極端元素」。
    3. 總共只有 4 種邊界組合：
        - 刪除最大的 3 個：差值為 `nums[N-4] - nums[0]`
        - 刪除最大的 2 個、最小的 1 個：差值為 `nums[N-3] - nums[1]`
        - 刪除最大的 1 個、最小的 2 個：差值為 `nums[N-2] - nums[2]`
        - 刪除最小的 3 個：差值為 `nums[N-1] - nums[3]`
    4. 使用大小為 4 的 Min-Heap 與 Max-Heap 取前 4 小與前 4 大，或直接排序。
- **複雜度**：排序解法 $O(N \log N)$ / 空間 $O(1)$；Heap 解法 $O(N)$ / 空間 $O(1)$。
- **陷阱**：負數取值溢位；$N \le 3$ 的邊界條件。

---

### 05. [Greedy] Maximum 24-Hour Time with Wildcards (時鐘通配符最大有效時間)

- **主考地點**：Google Taiwan (ChromeOS / Nest Device Group OA)
- **題目描述**：給定長度為 5 的字串 `time`（格式 `"HH:MM"`），部分字元可能為 `'?'`。請將所有 `'?'` 填入數字，使時間成為合法的 24 小時制時間 (`00:00` 至 `23:59`) 且數值最大。
- **限制條件**：字串嚴格符合 `"??" : "??"` 結構。
- **核心解法**：
  貪心由高位向低位判定：
    - `time[0]`（小時十位）：若為 `'?'`，觀察 `time[1]`；若 `time[1]` 在 `'4'` 到 `'9'` 之間，則最高只能填 `'1'`（因無 24:00 以上）；否則（即次位為 `'0'`~`'3'` 或 `'?'`）可填 `'2'`。
    - `time[1]`（小時個位）：若為 `'?'`，觀察已確定的 `time[0]`；若首位為 `'2'`，最高填 `'3'`；否則可填 `'9'`。
    - `time[3]`（分鐘十位）：若為 `'?'`，最高填 `'5'`。
    - `time[4]`（分鐘個位）：若為 `'?'`，最高填 `'9'`。
- **複雜度**：時間 $O(1)$，空間 $O(1)$。
- **陷阱**：`time[0]` 與 `time[1]` 互相牽制，需優先考量首位能填 `'2'` 的前置條件。

---

### 06. [Hash / Simulation] Most Booked Hotel Room (最多預訂飯店房間與字典序平局仲裁)

- **主考地點**：Google Taiwan (Android / Infrastructure Platform OA)
- **題目描述**：給定一系列飯店房態記錄字串（如 `["+1A", "+3E", "-1A", "+4F", "+1A"]`），`+` 代表預訂成功，`-` 代表退房。每間房間由樓層（0-9）與房號字母（A-Z）組成。計算被**成功預訂次數最多**的房間代號；若有平局，回傳字典序最小的房間代號。
- **限制條件**：日誌長度 $N \le 10^5$。
- **核心解法**：
    1. 初始化雜湊表 `booking_counts` 記錄各房間代號的預訂次數。
    2. 走訪每筆記錄：若字首為 `'-'` 則跳過（只統計預訂次數）；若為 `'+'`，取子字串 `entry[1:]`，於雜湊表中計數加 1。
    3. 維護 `max_count` 與最佳 `best_room`。當計數大於最大值，或計數相同且當前代號字典序小於 `best_room` 時更新。
- **複雜度**：時間 $O(N \cdot L)$，空間 $O(U \cdot L)$（$L \le 3$ 為代號長度，$U$ 為不同房間數）。
- **陷阱**：誤將 `-` 扣除計數（題目求預訂總次數而非最終入住房間）；平局時的字典序比較規則。

---

### 07. [Simulation] Watering Plants Across River (河邊往返澆花步數模擬)

- **主考地點**：Google Singapore (Google Pay / E-Commerce OA)
- **題目描述**：有 $N$ 株植物排成一列（索引 0 至 $N-1$），水源在位置 $-1$。澆水壺容量為 `capacity`。依序從 0 到 $N-1$ 澆花，每步移動距離為 1。若當前剩餘水量不足以完整灌溉下一株植物，必須折返水源完全裝滿再回到該株植物。求澆完所有植物的總步數。
- **限制條件**：$N \le 10^5$，$1 \le \text{plants}[i] \le \text{capacity} \le 10^9$。
- **核心解法**：
  單遍線性模擬：
    - 初始化 `steps = 0`, `current_water = capacity`。
    - 走訪索引 $i$ 從 0 到 $N-1$：
        - 若 `current_water >= plants[i]`：直接向前走 1 步到 $i$，`steps += 1`，`current_water -= plants[i]`。
        - 若 `current_water < plants[i]`：需要折返，從 $i-1$ 走到水源 $-1$（距離 $i$ 步），再從水源走回 $i$（距離 $i+1$ 步），共消耗 $2i + 1$ 步；重設 `current_water = capacity - plants[i]`，累加 `steps += 2*i + 1`。
- **複雜度**：時間 $O(N)$，空間 $O(1)$。
- **陷阱**：折返步數計算：是由前一株植物 $i-1$ 走回水源再走到當前株 $i$。

---

### 08. [DP] Min Absolute Difference of Server Loads (伺服器負載最小差雙分派)

- **主考地點**：Google Singapore (Cloud Platform Team OA)
- **題目描述**：給定一組陣列 `loads` 代表不同運算任務的負載值。現有 2 台完全相同的伺服器，需將所有任務分配給這兩台伺服器，使得兩台伺服器最終承受的總負載絕對差值最小。
- **限制條件**：任務數 $N \le 500$，單一任務負載 $\le 100$，總負載 $S \le 5 \times 10^4$。
- **核心解法**：
  等價於 0/1 背包問題：目標是從陣列中挑選一子集，使其總和 $s_1$ 最接近 $\lfloor S/2 \rfloor$。
    1. 計算總和 $S = \sum \text{loads}[i]$，目標上限 $W = \lfloor S/2 \rfloor$。
    2. 定義布林陣列 `dp[w]` 表示是否能湊出負載總和 $w$。初始 `dp[0] = true`。
    3. 對每個 load，倒序更新 `dp[w] = dp[w] || dp[w - load]`。
    4. 由 $W$ 遞減搜尋第一個為 `true` 的負載值 $s_1$，最小差即為 $S - 2s_1$。
- **複雜度**：時間 $O(N \cdot S)$，空間 $O(S)$（可用 64-bit word 或 bitset 加速 64 倍）。
- **陷阱**：正序更新會導致同一個任務重複使用（變成完全背包）；負載總和大於 32-bit 整數時的溢位。

---

### 09. [DP / LIS] Decreasing Subsequences Partitions (最少嚴格遞減子序列劃分)

- **主考地點**：Google Taiwan (Google Cloud / Workspace Infra OA)
- **題目描述**：給定一未排序整數陣列，將其拆分成若干個子序列，使得每個子序列中的元素皆呈現**嚴格遞減**。求最少需要切分成多少個子序列？
- **限制條件**：$N \le 10^5$，數值範圍 $[-10^9, 10^9]$。
- **核心解法**：
  根據 Dilworth 定理：在有限偏序集中，最小反鏈覆蓋數（最少遞減子序列數）等於最大鏈長度（最長不降子序列 Non-Decreasing Subsequence, LIS）。
    1. 耐心排序 (Patience Sorting) / 貪心二分搜尋：
    2. 維護陣列 `tails`，其中 `tails[k]` 代表第 $k$ 個遞減子序列當前尾端數值。
    3. 遍歷每個數字 $x$：二分搜尋找到第一個尾端值 $> x$ 的子序列並將其尾端更新為 $x$；若所有尾端皆 $\le x$，則必須新建一個子序列。
- **複雜度**：時間 $O(N \log N)$，空間 $O(N)$。
- **陷阱**：題目要求「嚴格遞減」，因此相等數值無法接在後面，二分搜尋需使用 `upper_bound` / 嚴格大於。

---

### 10. [Sliding Window] Ways to Split String into Good Substrings (相同獨特字符數的字串分割法)

- **主考地點**：Google Singapore (Search & Knowledge Graph OA)
- **題目描述**：給定一字串 `s`，在索引 $i$（$0 \le i < |s|-1$）處將其切分成左子字串 $s[0 \dots i]$ 與右子字串 $s[i+1 \dots |s|-1]$。若左右兩子字串包含的**相異字元種類數相同**，則稱此切法為 Good Split。求所有合法切法的總數。
- **限制條件**：字串長度 $|s| \le 10^5$，全為小寫英文字母。
- **核心解法**：
  前綴與後綴頻率計數：
    1. 預處理後綴相異字元數：`right_distinct[i]` 代表 $s[i \dots |s|-1]$ 的相異字元數。
    2. 由左向右掃描字串，使用 Hash Set 或計數陣列動態維護左側相異字元數 `left_distinct`。
    3. 當 `left_distinct == right_distinct[i+1]` 時，合法切法計數器加 1。
- **複雜度**：時間 $O(N)$，空間 $O(N)$ 或 $O(\Sigma)$。
- **陷阱**：切片不可為空字串，最後一個字元不可作為左字串切點。

---

### 11. [Binary Search] Compare Strings by Smallest Character Frequency (最小字元頻率字典比對)

- **主考地點**：Google Taiwan (Core Search Quality Team OA)
- **題目描述**：定義函式 $f(s)$ 為字串 $s$ 中字典序最小的字元在 $s$ 中出現的次數。例如 $f(\text{"dcce"}) = 2$（最小字元是 `'c'`，出現 2 次）。給定查詢陣列 `queries` 與比對陣列 `words`，對每個 `queries[i]`，計算有多少個 `words[j]` 滿足 $f(\text{queries}[i]) < f(\text{words}[j])$。
- **限制條件**：$|queries|, |words| \le 2000$，$|s| \le 10$。
- **核心解法**：
    1. 實作 $f(s)$：一次遍歷找出最小字元與其出現頻率。
    2. 計算所有 $words$ 的頻率值並排序成整數陣列 `word_freqs`。
    3. 對於每個查詢頻率 $q = f(\text{query})$，在已排序的 `word_freqs` 中透過二分搜尋（`bisect_right` / `upper_bound`）找出大於 $q$ 的元素個數。
- **複雜度**：時間 $O((Q + W) \cdot L + Q \log W)$，空間 $O(W)$。
- **陷阱**：因為字串長度 $L \le 10$，頻率最多為 10，亦可使用後綴和陣列以 $O(1)$ 查詢。

---

### 12. [Tree / BFS] Maximum Level Sum of a Binary Tree (二元樹最大層總和深度)

- **主考地點**：Google Taiwan / Singapore (Machine Learning Platform OA)
- **題目描述**：給定二元樹的根節點 `root`，根節點位於第 1 層。計算節點數值總和最大的層級編號（Level Index）。若有多個層級的總和相同，回傳**最小的層級編號**。
- **限制條件**：節點總數 $N \le 10^4$，節點值範圍 $[-10^5, 10^5]$。
- **核心解法**：
  標準 BFS 層序走訪 (Level-order Traversal)：
    1. 使用佇列維護每層節點，利用佇列當前長度批次彈出整層節點。
    2. 累加該層所有節點值為 `current_level_sum`。
    3. 若 `current_level_sum > max_sum`，更新 `max_sum` 與 `best_level`（嚴格大於確保平局取層數較小者）。
- **複雜度**：時間 $O(N)$，空間 $O(W)$（$W$ 為樹的最大寬度）。
- **陷阱**：節點數值可能為負數，初始 `max_sum` 必須設為負無窮大（如 `-math.MaxInt64`），不可設為 0。

---

### 13. [Sliding Window / Greedy] Largest Subarray Length K (長度為 K 的最大字典序子陣列)

- **主考地點**：Google Singapore (Google Cloud Platform OA)
- **題目描述**：給定由 $N$ 個**互不相同**整數組成的陣列 `nums`，以及整數 $K$。若子陣列 $A$ 與 $B$ 滿足其第一個不相等元素在 $A$ 中大於在 $B$ 中，則稱 $A$ 的字典序大於 $B$。找出長度固定為 $K$ 的所有連續子陣列中，字典序最大的一個。
- **限制條件**：$1 \le K \le N \le 10^5$；所有元素唯一。
- **核心解法**：
  貪心首元素最大化：
    - 長度為 $K$ 的子陣列其起始索引必定落於區間 $[0, N - K]$ 內。
    - 因為所有數字皆唯一，子陣列的字典序完全由其第一個元素的大小決定！
    - 只需要在 $[0, N - K]$ 區間內掃描找出最大值所在的索引 `best_idx`，回傳 `nums[best_idx : best_idx + K]`。
- **複雜度**：時間 $O(N)$，空間 $O(1)$。
- **陷阱**：起始索引的搜尋邊界必須是 $N - K$，不可超過；若有重複數字則退化為後綴陣列或 KMP，但題設保證元素唯一。

---

### 14. [Sliding Window] Fruit Into Baskets / Max Strawberries (至多兩種水果的最大採集量)

- **主考地點**：Google Taiwan (Pixel Camera / Sensors Team OA)
- **題目描述**：整數陣列 `tree` 代表一排果樹上結出的水果種類。你只有 2 個籃子，每個籃子只能裝單一種類的水果，且採集必須連續不可中斷。求最多能連續採集幾棵樹的水果？
- **限制條件**：$N \le 10^5$，$0 \le \text{tree}[i] < N$。
- **核心解法**：
  滑動窗口 (Sliding Window with At Most 2 Distinct Elements)：
    1. 維護窗口 $[L, R]$ 與各水果種類計數器雜湊表。
    2. 擴展右邊界 $R$，將 `tree[R]` 加入計數。
    3. 若雜湊表長度 $> 2$，持續收縮左邊界 $L$，遞減計數直至相異水果種類數降為 2。
    4. 記錄最大窗口長度 $R - L + 1$。
- **複雜度**：時間 $O(N)$，空間 $O(1)$（最多存 3 種水果資訊）。
- **陷阱**：收縮左邊界時計數歸零必須從雜湊表中刪除 key，否則 map 大小不變。

---

### 15. [DP / Combinatorics] Special Subsequence with Max Frequency Sum (長度為 K 且頻率和最大的相異字元子序列)

- **主考地點**：Google Singapore (Search Ranking Team OA)
- **題目描述**：給定一字串 `s` 與整數 $K$。定義一個「特殊子序列」為：長度恰為 $K$、且其中所有字元**彼此相異**的子序列。在所有特殊子序列中，計算其包含字元在原字串中出現頻率之和的最大值。求能取得此最大頻率和的特殊子序列個數（答案對 $10^9+7$ 取模）。
- **限制條件**：$1 \le K \le 26$，$K \le$ 相異字元數，$|s| \le 10^5$。
- **核心解法**：
  貪心頻率選取 + 組合計數 (Greedy Top-K + Combinatorics)：
    1. 統計 26 個字母在 `s` 中的總出現頻率。
    2. 將出現過的字母按頻率降序排序。
    3. 最大的頻率和必然是由頻率前 $K$ 大的字母構成。
    4. 若第 $K$ 大的頻率在周邊有重複字母（設頻率為 $F_{cut}$ 的字母共有 $M$ 個，而我們還需要選取 $R$ 個），則從這 $M$ 個字母中選出 $R$ 個的組合數為 $\binom{M}{R}$。
    5. 每個選中的字母在字串中出現 $count(c)$ 次，若需計算子序列在原字串中的排列出現總次數，則將各選定字母之頻率相乘 $\prod count(c_i)$。
- **複雜度**：時間 $O(N + \Sigma \log \Sigma)$，空間 $O(\Sigma)$。
- **陷阱**：分清問題是求「相異字元組合數」還是「原字串中的子序列實例數」；大數乘法與組合數模運算。

---

### 16. [Graph / MST] Server Spanning Network / Min Cost to Connect All Points (最小成本伺服器網絡互聯)

- **主考地點**：Google Taiwan (Hardware Infrastructure & Networking OA)
- **題目描述**：給定平面上 $N$ 個伺服器機房座標 `points[i] = [xi, yi]`。兩機房直接連通的光纖鋪設成本為曼哈頓距離 $|x_1 - x_2| + |y_1 - y_2|$。求將所有機房連通的最小總成本。
- **限制條件**：$N \le 1000$。
- **核心解法**：
  最小生成樹 (Minimum Spanning Tree, MST)：
    - 密圖特性（$N \le 1000$，邊數達 $10^6$），使用 Dense Prim 演算法維護未加入節點到樹的最短距離陣列，避免建立全部邊。
    - 初始化 `min_dist` 陣列為無窮大，隨機挑選 0 號節點加入樹中。
    - 重複 $N-1$ 次：挑選當前距離最小的未造訪節點加入，並以該節點更新其他節點的最短距離。
- **複雜度**：Prim 演算法時間 $O(N^2)$，空間 $O(N)$（比 Kruskal 的 $O(N^2 \log N)$ 更優）。
- **陷阱**：Kruskal 若顯式儲存全部邊會佔用較大記憶體且排序較慢；負座標距離計算時需取絕對值。

---

### 17. [Sweep-line / Heap] Meeting Rooms II / Resource Allocation Scheduler (會議室資源最佳化排程)

- **主考地點**：Google Singapore (Calendar / Workspace Core Team OA)
- **題目描述**：給定會議時間區間陣列 `intervals = [[start_i, end_i], ...]`，求同一時間至少需要多少間會議室，才能讓所有會議順利進行而不衝突。
- **限制條件**：$N \le 10^4$，$0 \le start_i < end_i \le 10^6$。
- **核心解法**：
  雙指針掃描線 (Two-Pointer Sweep-line) 或最小堆積 (Min-Heap)：
    - **方法一（Min-Heap）**：1. 將會議依 `start` 升序排序。2. 維護 Min-Heap 儲存使用中會議室的 `end` 時間。3. 遍歷每個會議：若堆頂結束時間 $\le$ 當前會議開始時間，表示可共用該會議室，將堆頂彈出；否則需新增會議室。將當前結束時間推入堆中。堆的最大大小即為答案。
- **複雜度**：時間 $O(N \log N)$，空間 $O(N)$。
- **陷阱**：前一場會議在時間 $T$ 結束，下一場在時間 $T$ 開始，兩者**不算重疊**（相交於端點不衝突）。

---

### 18. [Monotonic Stack] Car Fleet Collision Simulation (車隊追趕碰撞模擬)

- **主考地點**：Google Taiwan (Automotive OS / Android Auto Team OA)
- **題目描述**：目標終點為 `target` 英里處。有 $N$ 輛車，給定每輛車的起始位置 `position` 與行駛速度 `speed`。車輛無法超車；若快車追上慢車，快車必須降速與慢車併為同一個「車隊」（Car Fleet）。求最終抵達終點的車隊總數。
- **限制條件**：$N \le 10^5$，$target \le 10^6$。
- **核心解法**：
  位置降序排序 + 單調堆疊 (Monotonic Stack)：
    1. 計算每輛車抵達終點所需時間 $t = (\text{target} - \text{position}[i]) / \text{speed}[i]$。
    2. 將車輛依起始位置**由大到小（由近及遠）**排序。
    3. 遍歷排序後的車輛時間：若當前車輛抵達時間大於堆疊頂部車隊的時間，表示它追不上前車，會自成一個新車隊，將其時間壓入堆疊；若小於等於堆疊頂部，表示它必定在終點前追上前車併入車隊。
- **複雜度**：時間 $O(N \log N)$，空間 $O(N)$。
- **陷阱**：計算到達時間必須使用浮點數除法，整數截斷會導致碰撞判斷錯誤。

---

### 19. [Graph / BFS] Shortest Path in a Grid with Obstacles Elimination (消除障礙物的網格最短路徑)

- **主考地點**：Google Singapore (Google Maps Routing / Robotics Team OA)
- **題目描述**：給定 $M \times N$ 的網格，`0` 代表空地，`1` 代表障礙物。你可以至多消除 $K$ 個障礙物。求從左上角 $(0, 0)$ 到右下角 $(M-1, N-1)$ 的最短路徑步數。若無法抵達則回傳 -1。
- **限制條件**：$1 \le M, N \le 40$，$1 \le K \le M \cdot N$。
- **核心解法**：
  三維狀態 BFS (3D Breadth-First Search)：
    1. 剪枝策略：若 $K \ge M + N - 2$（曼哈頓距離），可直接消除直達，步數即為 $M + N - 2$。
    2. 狀態定義為 $(r, c, \text{rem\_k})$，表示當前位於 $(r, c)$ 且剩餘可消除障礙物次數為 $\text{rem\_k}$。
    3. 維護矩陣 `visited[r][c]` 記錄造訪此座標時保留的「最大剩餘消除次數」。若新路徑到達同一座標但剩餘次數不大於記錄值，則剪枝。
    4. BFS 佇列按層推進，首次抵達終點時的層數即為最短路徑。
- **複雜度**：時間 $O(M \cdot N \cdot K)$，空間 $O(M \cdot N \cdot K)$。
- **陷阱**：若未進行 $K \ge M+N-2$ 的快速剪枝，最壞情況可能超時；終點即為起點 $(0,0)$ 且長寬為 1 的極端案例。

---

### 20. [DP] Sentence Screen Fitting (螢幕排版行字填充)

- **主考地點**：Google Taiwan / APAC (Chrome / Docs / Display Team OA)
- **題目描述**：給定一句話拆分出的單字陣列 `sentence` 與螢幕尺寸 `rows x cols`。單字不能跨行拆分，同一行相鄰單字之間必須有一個空格。當一句話排版結束後可立即重新開始重複排版。求整個螢幕能完整顯示多少次該句子？
- **限制條件**：$N \le 100$，$rows, cols \le 2 \times 10^4$，單字長度 $\le 10$。
- **核心解法**：
  跳躍動態規劃預處理 (Jump DP Preprocessing)：
    1. 若單一單字長度大於 `cols`，直接回傳 0。
    2. 預處理：對每個單字索引 $i$（代表若某行開頭是第 $i$ 個單字）：
        - 模擬在長度為 `cols` 的行中依序塞入單字，計算能容納多少個單字（記為 `next_index` 與 `sentence_completed_count`）。
    3. 模擬 `rows` 行：由第 0 個單字出發，每推進一行即可透過預處理表 $O(1)$ 跳至下一行的起始單字，並累加完成句數。
- **複雜度**：預處理時間 $O(N \cdot \text{cols})$，排版模擬 $O(\text{rows})$，總空間 $O(N)$。
- **陷阱**：行尾的空格不可佔用 `cols` 邊界外的位置；避免逐行、逐字直接模擬導致的 $O(\text{rows} \times \text{cols})$ TLE。

---

## 3. 面試準備建議與 APAC 應試策略

1. **時間分配**：Google OA 通常為 2 題 / 60~90 分鐘。建議在開考前 5 分鐘通讀兩題，挑選概念明確的題目先拿滿分。
2. **測資全面性**：Google 隱藏測資（Hidden Test Cases）涵蓋極值、溢位、負數、孤立圖形與重複元素。寫完後務必手動 Dry-Run 邊界測資。
3. **時間複雜度嚴格度**：暴力解法（如 $O(N^2)$ 或未剪枝遞迴）必定於大型測資逾時 (TLE)。若輸入規模達到 $N = 10^5$，算法複雜度必須壓在 $O(N)$ 或 $O(N \log N)$ 之內。
