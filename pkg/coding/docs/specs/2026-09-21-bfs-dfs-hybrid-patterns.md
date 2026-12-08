# 規格文件：BFS/DFS 混合搜尋架構（Hybrid Patterns）與實作模組

- 日期：2026-09-21
- 狀態：Approved
- 目標：
  1. 系統性梳理圖論中「BFS + DFS」與「DFS + BFS」兩大高頻混合架構 Pattern。
  2. 於 `docs/tutorials/` 建立領域教學文件，補齊跨產業（資安、編譯器、雲端調度、金融反洗錢、遊戲導航）的「使用場景」。
  3. 於 `coding/` 建立兩大指標題目的完整 Go 模組實作（Word Ladder II 與 Strongly Connected Components），符合專案零外部依賴、語意化命名、table-driven 測試與 example 規範。

---

## 1. 核心架構 Pattern 定義

### Pattern 1: BFS + DFS（廣度定界／分層 $\rightarrow$ 深度回溯／推流）
- **核心職責**：
  - 第一階段 (BFS)：計算全域最短跳數／標記層級，過濾回頭路與循環，建立前驅 DAG（有向無環圖）或距離場。
  - 第二階段 (DFS)：在嚴格受限的最短路 DAG 內進行回溯（Backtracking）枚舉所有解，或搭配當前弧優化（Current-arc Optimization）推進阻塞流。
- **代表演算法**：Dinic Network Flow, Word Ladder II, Hazard Field + Tactical Pathfinding.

### Pattern 2: DFS + BFS（深度縮點／拓撲分解 $\rightarrow$ 廣度尋徑／擴散）
- **核心職責**：
  - 第一階段 (DFS)：利用走訪時間戳與追溯值（Tarjan DFN/Low）辨識強連通分量（SCC）或割點，完成圖的「拓撲降維／縮點」。
  - 第二階段 (BFS)：在縮點後生成的無環 DAG 上，以佇列進行層序拓撲排序（Kahn's Algorithm），計算批次平行層級、關鍵路徑與最短/最長工期。
- **代表演算法**：Tarjan SCC + Topological BFS, Biconnected Components + Multi-source Impact Propagation, Hierarchical Pathfinding (HPA*).

---

## 2. 產出檔案配置與目錄佈局

```tree
coding/
├── docs/
│   ├── specs/
│   │   └── 2026-09-21-bfs-dfs-hybrid-patterns.md   # 本規格文件
│   └── tutorials/
│       └── bfs-dfs-hybrid-patterns.md              # 領域教學文件（含 6 大產業使用場景）
└── hard/
    ├── leetcode/
    │   └── word_ladder_ii/                         # BFS + DFS 指標模組
    │       ├── README.md
    │       ├── word_ladder_ii.go
    │       ├── word_ladder_ii_test.go
    │       ├── example_word_ladder_ii.go
    │       └── main.go
    └── general/
        └── strongly_connected_components/          # DFS + BFS 指標模組
            ├── README.md
            ├── strongly_connected_components.go
            ├── strongly_connected_components_test.go
            ├── example_strongly_connected_components.go
            └── main.go
```

---

## 3. 模組 API 規格

### 3.1 `hard/leetcode/word_ladder_ii/`
- **套件**：`package main`
- **函式簽名**：
  ```go
  func FindLadders(beginWord, endWord string, wordList []string) [][]string
  ```
- **核心邏輯**：
  1. 建構單一字元通用通配符映射表（Wildcard Pattern Index），將找相鄰節點複雜度從 $O(N^2 \cdot L)$ 降至 $O(N \cdot L^2)$。
  2. 執行雙向或單向分層 BFS，記錄達到 `endWord` 的最短距離與各節點的前驅集合 `predecessors[targetWord] -> []string`。
  3. 執行 DFS Backtracking，從 `endWord` 回溯所有長度恰為最短距離的完整轉換序列。

### 3.2 `hard/general/strongly_connected_components/`
- **套件**：`package main`
- **函式簽名與型別**：
  ```go
  type ComponentDAG struct {
      SCCCount    int
      NodeToSCC   []int
      Components  [][]int
      AdjList     [][]int
      InDegrees   []int
  }

  type TaskScheduleResult struct {
      SCCs           [][]int
      BatchLayers    [][]int
      TotalDuration  int
      CriticalPath   []int
  }

  func FindSCCsTarjan(nodeCount int, edges [][]int) [][]int
  func BuildCondensedDAG(nodeCount int, edges [][]int, sccs [][]int) *ComponentDAG
  func ScheduleTasksWithCycles(taskCount int, dependencies [][]int, taskDurations []int) TaskScheduleResult
  ```
- **核心邏輯**：
  1. `FindSCCsTarjan`：以 DFS 遞迴維護 `discoveryTime`、`lowestReachable` 及追蹤堆疊，識別循環群組。
  2. `BuildCondensedDAG`：將相同 SCC 節點壓縮成超級節點，建立跨 SCC 的有向無環依賴邊並計算入度。
  3. `ScheduleTasksWithCycles`：以 BFS Kahn's Algorithm 層序推進，輸出各批次可平行執行的任務組與最長工期。

---

## 4. 驗證標準 (Verification Criteria)

- 所有單元測試皆採 Table-driven 測試，包含正常情境、無解情境與 Corner Cases。
- `go test -v ./hard/leetcode/word_ladder_ii/...` 通過。
- `go test -v ./hard/general/strongly_connected_components/...` 通過。
- `go build ./...` 與 `go vet ./...` 零錯誤通過。
- `coding/README.md` 目錄索引正確收錄兩大題型。
