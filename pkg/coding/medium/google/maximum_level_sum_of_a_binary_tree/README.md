---
platform: leetcode
level: medium
company: google
number: LC-1161
time_complexity: easy O(N x H) -> hard O(N)
space_complexity: easy O(N) -> hard O(W)
---

# Maximum Level Sum of a Binary Tree (二元樹最大層總和深度)

> **商業類比**：分散式系統拓撲階層流量稽核——將呼叫鏈樹狀結構按層級匯總各層節點資源消耗，精準定位總負載最高的層級；若有多層負載相同，優先回傳最淺層（最接近入口閘道）的層級編號。

## Problem

給定二元樹的根節點 `root`，根節點位於第 `1` 層，其子節點位於第 `2` 層，依此類推。請計算所有層級中，節點數值總和最大的層級編號；若存在多個總和相同的層級，回傳**最小的層級編號**。若樹為空（`root == nil`），回傳 `0`。

### Signature

```go
func MaxLevelSum(root *ds.TreeNode[int]) int
```

### Constraints

- 樹中節點總數 $N \in [0, 10^4]$
- $-10^5 \le \text{Node.Val} \le 10^5$

### Worked Example

- 輸入：`root = [1, 7, 0, 7, -8, null, null]`
  - Level 1: `1`（總和 = `1`）
  - Level 2: `7 + 0 = 7`（總和 = `7`）
  - Level 3: `7 + (-8) = -1`（總和 = `-1`）
- 輸出：`2`

```mermaid
graph TD
    N1["Level 1: 1"] --> N2["Level 2: 7"]
    N1 --> N3["Level 2: 0"]
    N2 --> N4["Level 3: 7"]
    N2 --> N5["Level 3: -8"]
```

## 解題口訣

> **口訣:** BFS 鎖定每層大小批次累加總和, 最大值初始化為負無窮且只用嚴格大於更新, 平手自然保留最淺層.

## Data Structures

| 資料結構 | 儲存內容 | 適用原因 | 操作時間複雜度 |
| --- | --- | --- | --- |
| `[]*ds.TreeNode[int]` (FIFO Queue) | BFS 當前層與下一層待展開節點 | 以 `len(queue)` 批次鎖定整層邊界，空間僅取決於樹的最大寬度 $W$ | 進出佇列均攤 $O(1)$ |
| `[]int` (`levelSums`) | DFS 各深度的累加總和 | 遞迴走訪時依 `depth - 1` 索引累加，適合極寬但淺的樹或需平行/前序處理的場景 | 索引存取與追加 $O(1)$ |

## Solving Direction

1. **BFS 層序批次累加**：每輪迴圈先記錄當前佇列長度 `levelSize`，僅彈出該層 `levelSize` 個節點並累加 `currentSum`，同時將左右子節點推入佇列供下一層使用。
2. **DFS 深度分桶累加**：以前序走訪傳遞 `depth`，若 `depth > len(levelSums)` 則擴充切片，將節點值加至 `levelSums[depth-1]`，走訪完畢後線性掃描最大值。
3. **負數與平局不變量**：由於節點值可為負數，`maxSum` 必須初始化為 `math.MinInt`（不可為 `0`）；比較時採用嚴格大於 `currentSum > maxSum`，確保總和相同時保留較小層級編號。
4. **為何暴力法低效**：若先計算樹高 $H$ 再對每一層重複從根節點搜尋，最壞時間複雜度達 $O(N \cdot H)$；單遍 BFS / DFS 皆只需 $O(N)$。

## Sub-problems

1. **層總和策略介面**：由 `LevelSumFinder`（`level_sum_finder.go`）抽象最大層級總和查詢策略。
2. **BFS 層序實作**：由 `BFSLevelFinder`（`bfs_level_finder.go`）以佇列批次走訪每一層，時間 $O(N)$、空間 $O(W)$。
3. **DFS 深度實作**：由 `DFSLevelFinder`（`dfs_level_finder.go`）以遞迴深度切片累加各層總和，時間 $O(N)$、空間 $O(H)$。

## Composition

`LevelSumAnalyzer`（`maximum_level_sum_of_a_binary_tree.go`）注入 `LevelSumFinder` 並暴露預設入口 `MaxLevelSum`：

```mermaid
flowchart LR
    Entry["LevelSumAnalyzer (maximum_level_sum_of_a_binary_tree.go)"] --> Finder["LevelSumFinder Interface (level_sum_finder.go)"]
    Finder --> BFS["BFSLevelFinder (bfs_level_finder.go)"]
    Finder --> DFS["DFSLevelFinder (dfs_level_finder.go)"]
    BFS -.-> TreeNode["ds.TreeNode[int] (pkg/data_structure)"]
    DFS -.-> TreeNode
```

- **變體替換**：透過 `NewLevelSumAnalyzer(NewDFSLevelFinder())` 可將層序佇列法替換為深度優先累加，例如在樹極寬但深度較淺時節省記憶體。

## Edge Cases

- 空樹（`root == nil`）：回傳 `0`。
- 全負數節點（如 `[-100, -200, -300, -20, -5, -10]`）：不能將 `maxSum` 預設為 `0`，應正確回傳 `-10 - 5 - 20 = -35` 所在的第 `3` 層。
- 多層總和相同（Tie-breaking）：例如第 1 層與第 2 層總和皆為 `10`，必須回傳較小的層級 `1`。
- 單節點樹：回傳 `1`。
- 單邊斜曲樹（Skewed Tree）：驗證佇列與遞迴深度均不會遺漏層級。
