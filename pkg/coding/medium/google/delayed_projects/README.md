---
platform: general
level: medium
company: google
time_complexity: easy O(V x (V + E)) -> hard O(V + E + V log V)
space_complexity: easy O(V + E) -> hard O(V + E)
---

# Delayed Projects (專案依賴與延遲擴散)

> **商業類比**：微服務與專案排程中的「連鎖延遲影響分析（Blast Radius Analysis）」——當底層核心服務或前置里程碑發生延誤時，快速盤點所有直接與間接受牽連的下游專案，並在存在循環依賴時立即發出告警。

## Problem

給定一組專案名稱列表 `projects`、單向依賴邊列表 `dependencies`（其中 `[dependent, prerequisite]` 代表 `dependent` 依賴 `prerequisite`，即 `prerequisite` 必須先完成），以及初始延遲專案列表 `initialDelayed`。

若某個前置專案延遲，所有直接或間接依賴它的下游專案皆會延遲。請找出所有最終受到影響的延遲專案列表（包含初始延遲專案），並**依字典序由小到大排序**回傳；若依賴關係中存在**循環依賴（Cycle）**，則回傳 `ErrCyclicDependency`。

### Signature

```go
func FindDelayedProjects(projects []string, dependencies [][2]string, initialDelayed []string) ([]string, error)
```

### Constraints

- $1 \le |\text{projects}| \le 10^4$
- $0 \le |\text{dependencies}| \le 5 \times 10^4$
- $0 \le |\text{initialDelayed}| \le |\text{projects}|$
- 依賴關係可能包含重複邊、孤立節點或自環（Self-loop）。

### Worked Example

- `projects = ["A", "B", "C", "D", "E"]`
- `dependencies = [["B", "A"], ["C", "B"], ["D", "A"], ["E", "D"]]`（`B` 依賴 `A`、`C` 依賴 `B`、`D` 依賴 `A`、`E` 依賴 `D`）
- `initialDelayed = ["B"]`
- 輸出：`["B", "C"]`, `nil`（`A`、`D`、`E` 不受 `B` 延遲影響）

```mermaid
graph LR
    A["Project A"] --> B["Project B (Initial Delayed)"]
    B --> C["Project C (Delayed)"]
    A --> D["Project D"]
    D --> E["Project E"]
```

## 解題口訣

> **口訣:** 依賴邊反轉成前置指向下游, 先跑 Kahn 拓撲驗證無環, 再從初始延遲多源 BFS/DFS 擴散並依字典序排序.

## Data Structures

| 資料結構 | 儲存內容 | 適用原因 | 操作時間複雜度 |
| --- | --- | --- | --- |
| `graph.Graph[string]` | 正向依賴有向圖（`prerequisite -> dependent`） | 支援 $O(1)$ 節點查詢與順向鄰居展開，天然對應影響擴散方向 |建圖 $O(V + E)$ |
| `[]string` (FIFO Queue) / Recursion Stack | BFS 待展開節點佇列 / DFS 遞迴堆疊 | 確保每個受影響節點最多被擴散一次 | 單次進出 $O(1)$ |
| `map[string]bool` (`visited`) | 已標記延遲的專案集合 | 去重並防止重複遍歷同一個下游節點 | 查詢/插入 $O(1)$ |
| `inDegreeMap` (Kahn's Sort) | 各專案的未滿足前置依賴數 | 在展開前驗證整張圖是否為合法 DAG，偵測循環依賴 | 拓撲驗證 $O(V + E)$ |

## Solving Direction

1. **反向直覺修正**：輸入邊 `[A, B]` 代表 `A` 依賴 `B`，但延遲是由前置專案流向下游，因此必須建立 `B -> A` 的有向邊。
2. **循環依賴檢查（DAG Invariant）**：利用 `pkg/algo/graph` 提供的 `KahnTopologicalSort` 檢查圖中是否存在任何有向環（含自環與孤立子圖中的環），若有環立即中止並回報 `ErrCyclicDependency`。
3. **多源圖遍歷（Multi-Source BFS / DFS）**：將所有合法的 `initialDelayed` 專案同時標記為已造訪並作為起點，沿 `B -> A` 邊擴散至所有可達節點，最後排序回傳。
4. **為何暴力法 TLE**：若對每個專案各自執行可達性檢查，最壞時間複雜度達 $O(V \cdot (V + E))$；多源單遍遍歷僅需 $O(V + E)$。

## Sub-problems

1. **建構順向依賴圖**：由 `DependencyGraphBuilder`（`dependency_graph.go`）將 `projects` 與 `dependencies` 轉為 `graph.Graph[string]`，複雜度 $O(V + E)$。
2. **循環依賴偵測**：由 `CycleDetector`（`cycle_detector.go`）呼叫 `KahnTopologicalSort` 檢查 DAG 合法性，複雜度 $O(V + E)$。
3. **延遲影響擴散**：由 `DelayPropagator` 介面與兩個實作 `BFSPropagator`（`bfs_propagator.go`）、`DFSPropagator`（`dfs_propagator.go`）執行多源圖遍歷與字典序排序，複雜度 $O(V + E + V \log V)$。

## Composition

`ProjectDelayAnalyzer`（`delayed_projects.go`）負責串接建圖、環偵測與擴散策略：

```mermaid
flowchart LR
    Entry["ProjectDelayAnalyzer (delayed_projects.go)"] --> Builder["DependencyGraphBuilder (dependency_graph.go)"]
    Entry --> Detector["CycleDetector (cycle_detector.go)"]
    Entry --> Propagator["DelayPropagator Interface (delay_propagator.go)"]
    Propagator --> BFS["BFSPropagator (bfs_propagator.go)"]
    Propagator --> DFS["DFSPropagator (dfs_propagator.go)"]
```

- **變體替換**：透過 `DelayPropagator` 介面可在廣度優先（`BFSPropagator`）與深度優先（`DFSPropagator`）之間無縫切換。

## Edge Cases

- `initialDelayed` 為空陣列：回傳空切片 `[]string{}`。
- 存在循環依賴（如 `A -> B -> A` 或自環 `A -> A`）：即使該環與 `initialDelayed` 不相連，仍應回傳 `ErrCyclicDependency`。
- 重複依賴邊（如兩次出現 `["B", "A"]`）：圖遍歷與 `visited` 集合應正確去重，不影響結果。
- 孤立節點（無任何依賴邊）：若在 `initialDelayed` 中應正確被回傳；若不在則不受影響。
- `initialDelayed` 包含重複專案名稱或未出現在 `projects` 中的專案：自動去重並納入圖中處理。
