---
platform: hackerrank
level: hard
time_complexity: easy O(E x |f|) -> hard O(V x V x E)
space_complexity: easy O(V + E) -> hard O(V + E)
---

# Maximum Network Flow & Bipartite Matching (Dinic's Algorithm)

## 1. 題目背景與 HackerRank 來源

- **HackerRank 類別**：Graph Theory / Network Flow / Bipartite Matching
- **難度分級**：Hard / Advanced
- **業務場景**：資料中心跨主機網路頻寬排程、航班機組人員最佳化排班分配、供應鏈物流管線最大吞吐量計算。

---

## 2. 題目完整描述 (Problem Statement)

給定一個具有 $n$ 個頂點（標號 $0$ 至 $n - 1$）的有向圖，每條邊具有一個最大傳輸容量 $c(u, v) \ge 0$。
指定源點 (Source) $s$ 與匯點 (Sink) $t$。在滿足下列兩項物理限制下，請計算從 $s$ 輸送至 $t$ 的**最大網絡流量 (Maximum Flow)**：

1. **容量限制 (Capacity Constraint)**：每條邊上的流量不得超過該邊容量，即 $0 \le f(u, v) \le c(u, v)$。
2. **流量守恆 (Flow Conservation)**：除源點 $s$ 與匯點 $t$ 外，任何中間節點的流入總量必須嚴格等於流出總量：
   $$\sum_{u} f(u, v) = \sum_{w} f(v, w) \quad (\forall v \neq s, t)$$

此外，模組支援將**最大二分圖匹配 (Maximum Bipartite Matching)** 問題正規化為最大流問題並求解。

---

## 解題口訣

> **口訣:** Dinic 先用 BFS 建分層圖確認可達匯點, 再用 DFS 搭配當前弧優化與反向邊一次推完阻塞流.

---

## 3. 函式簽名與參數規格 (Function Signature & Parameters)

```go
func MaxFlowDinic(vertexCount int, edges [][]int, sourceNode, sinkNode int) int
func MaxBipartiteMatching(leftSize, rightSize int, matches [][]int) int
```

- **輸入參數**：
    - `MaxFlowDinic`：節點數 `vertexCount`、邊資訊 `[fromNode, toNode, capacity]`、源點 `sourceNode`、匯點 `sinkNode`。
    - `MaxBipartiteMatching`：左側集合大小 `leftSize`、右側集合大小 `rightSize`、匹配對 `[leftNode, rightNode]`（其中 $leftNode \in [0, leftSize-1], rightNode \in [0, rightSize-1]$）。
- **回傳值**：
    - `int`：最大可輸送流量或最大匹配數對。

---

## 4. 範例演示與圖解 (Example Walkthrough)

### 範例輸入：經典 4 節點菱形網絡

- 節點數 $n = 4$，源點 $s = 0$，匯點 $t = 3$
- 邊容量：
    ```
    (0 -> 1, cap: 10)
    (0 -> 2, cap: 10)
    (1 -> 2, cap: 2)
    (1 -> 3, cap: 4)
    (2 -> 3, cap: 9)
    ```

```mermaid
graph LR
    N0["Node 0 (Source)"]
    N1["Node 1"]
    N2["Node 2"]
    N3["Node 3 (Sink)"]

    N0 -->|cap: 10| N1
    N0 -->|cap: 10| N2
    N1 -->|cap: 2| N2
    N1 -->|cap: 4| N3
    N2 -->|cap: 9| N3
```

### 逐步增廣演練

1. **BFS 建立分層圖**：
    - $level[0] = 0$
    - $level[1] = 1, level[2] = 1$
    - $level[3] = 2$
2. **DFS 尋找阻塞流 (Blocking Flow)**：
    - 路徑 1：$0 \to 1 \to 3$（瓶頸為邊 $1 \to 3$，容量 4）$\implies$ 推送流量 4。
    - 路徑 2：$0 \to 2 \to 3$（瓶頸為邊 $2 \to 3$，容量 9）$\implies$ 推送流量 9。
    - 此時 $level[3] = 2$ 的增廣路徑全滿，本輪分層圖阻塞流總和為 $4 + 9 = 13$。
3. **第二輪 BFS**：
    - 邊 $1 \to 3$ 已滿（剩餘容量 0），邊 $2 \to 3$ 已滿。
    - 匯點 3 不可達！BFS 回傳 `false`。演算法結束。
4. **最大流結果**：$13$。

---

## 5. 二分圖匹配歸約為最大流 (Reduction to Flow Network)

若要求解左側集合 $L$ 與右側集合 $R$ 的最大二分圖匹配：

1. 建立虛擬源點 $S$ 與虛擬匯點 $T$。
2. 對每個左側節點 $u \in L$，連一條邊 $S \to u$，容量 $cap = 1$。
3. 對每個右側節點 $v \in R$，連一條邊 $v \to T$，容量 $cap = 1$。
4. 對原二分圖中的每條可行邊 $(u, v)$，連一條邊 $u \to v$，容量 $cap = 1$。
5. 計算 $S \to T$ 的最大流即為**最大匹配數**。

---

## 6. 演算法對比與 Dinic 優勢 (Why Dinic's Algorithm?)

| 演算法                | 時間複雜度（一般網絡） | 時間複雜度（單位容量二分圖） | 特點與瓶頸                                                  |
| :-------------------- | :--------------------: | :--------------------------: | :---------------------------------------------------------- |
| **Ford-Fulkerson**    |  $O(E \cdot f_{max})$  |        $O(E \cdot V)$        | 若容量極大（例如 $10^9$），增廣步長為 1 時會嚴重超時        |
| **Edmonds-Karp**      |    $O(V \cdot E^2)$    |        $O(V \cdot E)$        | 使用 BFS 尋找最短增廣路徑，但每條路徑單獨增廣，邊數多時較慢 |
| **Dinic's Algorithm** |     **$O(V^2 E)$**     |     **$O(E \sqrt{V})$**      | **建立分層圖一次推送多條阻塞流，配合當前弧優化極速收斂**    |

---

## 7. 複雜度深入分析 (Complexity Analysis)

- **一般網絡**：
    - 分層圖至多重建 $V$ 次（每次至少使 $level[t]$ 增加 1）。
    - 單次分層圖中的阻塞流 DFS 在當前弧優化下耗時 $O(VE)$。
    - 總時間複雜度：$O(V^2 E)$。
- **單位網絡（如二分圖匹配）**：
    - 由於所有邊容量均為 1，分層圖重構次數被限制在 $O(\sqrt{V})$ 次以內。
    - 總時間複雜度：$O(E \sqrt{V})$，等價於 Hopcroft-Karp 演算法，在 $V, E \le 10^4$ 規模下耗時低於 **5ms**。
- **空間複雜度**：$O(V + E)$
    - 鄰接殘量網絡與反向邊指標。

---

## 8. 面試常見陷阱與 Corner Cases

- ⚠️ **殘量網絡反向邊 (Reverse Edges)**：每加入一條容量為 $C$ 的正向邊 $u \to v$，必須同步加入一條容量為 $0$ 的反向邊 $v \to u$。反向邊的流量必須與正向邊相反（$flow_{rev} = -flow$），否則將失去「反悔增廣」的能力。
- ⚠️ **當前弧優化 (Current-arc Optimization)**：DFS 中若未維護 `ptr[u]`，會導致大量遍歷已滿容量的死路邊，使時間複雜度退化回 $O(V E^2)$。
- 📖 **混合搜尋模式解析**：關於為何先以 BFS 分層再以 DFS 推進阻塞流的架構心智模型與其他產業場景，請參閱領域教學文件 [`docs/tutorials/bfs-dfs-hybrid-patterns.md`](../../../docs/tutorials/bfs-dfs-hybrid-patterns.md)。

