---
platform: general
level: hard
time_complexity: easy O(V x (V + E)) -> hard O(V + E)
space_complexity: easy O(V + E) -> hard O(V + E)
---

# Strongly Connected Components & Dependency Scheduling (Tarjan DFS + Topological BFS)

## 1. 題目背景與來源

- **類別**：Graph Theory / Tarjan's Algorithm / Topological Sort / Critical Path Method (CPM)
- **難度分級**：Hard
- **業務場景**：
    - **Monorepo 與 CI/CD 構建排程**：大型微服務專案中，模組間常因介面或型別定義引發循環依賴（Circular Dependencies）。傳統拓撲排程因循環報錯中斷，需先透過 Tarjan 縮點將循環組聚合為單一構建批次，再以 BFS 算出最大平行構建層級與最長工期關鍵路徑。
    - **金融交易反洗錢 (AML)**：偵測多帳戶之間的閉環循環洗錢交易（洗盤環），並以 BFS 廣度傳播分析資金向下游正常帳戶的污染程度。

---

## 2. 題目完整描述 (Problem Statement)

給定一個包含 $N$ 個任務（編號 $0$ 至 $N-1$）與有向依賴邊清單 `dependencies`（每條邊 `[u, v]` 表示任務 $u$ 必須在任務 $v$ 開始前完成，即 $u \to v$）。每個任務具有一個耗時 `taskDurations[i]`。

圖中可能存在**循環依賴（Cycles）**。請設計一個排程解析器：

1. 使用 **Tarjan DFS** 找出圖中所有**強連通分量 (Strongly Connected Components, SCC)**。
2. 將相互循環依賴的任務縮點為超級節點，生成無環依賴圖（Component DAG）。同一 SCC 內的所有任務視為共同編譯/執行單元，其耗時為該 SCC 內各任務耗時之總和。
3. 在縮點後的 DAG 上，利用 **BFS 拓撲分層（Kahn's Algorithm）** 輸出各批次可平行執行的任務組（`BatchLayers`），並計算完成所有任務的最長關鍵路徑總耗時（`TotalDuration`）。

```go
type ComponentDAG struct {
    SCCCount    int
    NodeToSCC   []int
    Components  [][]int
    AdjList     [][]int
    InDegrees   []int
}

type TaskScheduleResult struct {
    SCCs          [][]int
    BatchLayers   [][]int
    TotalDuration int
}

func FindSCCsTarjan(nodeCount int, edges [][]int) [][]int
func BuildCondensedDAG(nodeCount int, edges [][]int, sccs [][]int) *ComponentDAG
func ScheduleTasksWithCycles(taskCount int, dependencies [][]int, taskDurations []int) TaskScheduleResult
```

---

## 解題口訣

> **口訣:** 先用 Tarjan DFS 依時間戳與 low 值將有環依賴縮點成無環 Component DAG, 再在 DAG 上用 Kahn BFS 依入度為 0 分層平行排程並遞推關鍵路徑總耗時.

---

## 3. 架構設計：為什麼是 DFS + BFS？

### 職責分工

1. **Phase 1 (DFS - 拓撲降維與連通分解)**：
    - 有向圖若含有環，則不存在全域拓撲序，一般的 BFS 或動態規劃直接失效。
    - Tarjan 演算法透過 DFS 維護訪查時間戳（`discoveryTime`）與最高可回溯祖先（`lowestReachable`），能在單次深度走訪 $O(V + E)$ 內精準切割出所有強連通分量（SCC），將環狀依賴降維收縮為無環 DAG。Kahn's Algorithm
2. **Phase 2 (BFS - 宏觀平行分層與工期推進)**：
    - 縮點後得到的 Component DAG 保證無環。
    - 以入度為 0 的節點為種子推入佇列，層序展開 BFS（Kahn's Algorithm），能自然分層計算出每一輪可完全平行發派的批次任務，並以動態規劃前進推導關鍵路徑總時長。

```mermaid
graph TD
    subgraph OriginalGraph["原始依賴圖 (包含循環依賴)"]
        T0["Task 0 (10s)"] --> T1["Task 1 (20s)"]
        T1 --> T2["Task 2 (15s)"]
        T2 --> T0
        T1 --> T3["Task 3 (30s)"]
        T3 --> T4["Task 4 (25s)"]
        style T0 fill:#f96,stroke:#333
        style T1 fill:#f96,stroke:#333
        style T2 fill:#f96,stroke:#333
    end

    subgraph CondensedDAG["縮點後之 Component DAG"]
        SCC0["SCC 0: [Task 0, 1, 2]<br/>Duration: 45s"] --> SCC1["SCC 1: [Task 3]<br/>Duration: 30s"]
        SCC1 --> SCC2["SCC 2: [Task 4]<br/>Duration: 25s"]
    end

    subgraph BFSSchedule["BFS 拓撲平行分層"]
        L0["Layer 0: Batch [SCC 0]"] ==> L1["Layer 1: Batch [SCC 1]"] ==> L2["Layer 2: Batch [SCC 2]"]
    end

    OriginalGraph ==> CondensedDAG ==> BFSSchedule
```

---

## 4. 複雜度分析 (Complexity Analysis)

- **時間複雜度**：
    - Tarjan DFS 走訪：$O(V + E)$，每條邊與節點各被訪問常數次。
    - DAG 縮點與邊去重：$O(V + E)$。
    - BFS 拓撲分層與關鍵路徑計算：$O(V_{scc} + E_{scc}) \le O(V + E)$。
    - BFS 拓撲分層與關鍵路徑計算：$O(V_{scc} + E_{scc}) \le O(V + E)$。
    - 總時間複雜度：**$O(V + E)$**。
- **空間複雜度**：$O(V + E)$，用於鄰接表、走訪堆疊、時間戳陣列與縮點後 DAG。

---

## 5. 常見邊界與 Corner Cases

1. **圖中無任何環（本身即為 DAG）**：每個節點自成一個大小為 1 的 SCC，正常進行 BFS 拓撲排程。
2. **全圖單一大環**：所有節點收縮為單一超級節點，批次層數為 1，耗時為所有節點耗時總和。
3. **存在孤立節點（無任何依賴）**：在第一輪（Layer 0）與其他入度為 0 的節點平行啟動。
4. **自環（Self-loop, $u \to u$）**：節點直接依賴自己，Tarjan 能夠正確識別並包含於該節點的 SCC 中。
