---
platform: hackerrank
level: hard
time_complexity: easy O(V x V) -> hard O((V + E) log V)
space_complexity: easy O(V x V) -> hard O(V + E)
---

# Dijkstra: Shortest Reach 2 (Single-Source Shortest Path)

## 1. 題目背景與 HackerRank 來源

- **HackerRank 類別**：Graph Theory / Search / Priority Queue
- **難度分級**：Medium / Intermediate
- **業務場景**：通訊網路延遲路由規劃、物聯網節點訊號傳遞、物流倉儲最短配送路徑計算。

---

## 2. 題目完整描述 (Problem Statement)

給定一個無向帶權圖 (Undirected Weighted Graph)，節點標號由 $1$ 到 $n$。圖中共有 $m$ 條邊，每條邊由三個整數 $(u, v, w)$ 定義，表示頂點 $u$ 與頂點 $v$ 之間有一條雙向邊，權重（長度/延遲）為 $w$。

給定一個指定的出發起點 $s$，請計算從 $s$ 出發到達圖中**所有其他節點的最短路徑距離**。

- 若目標節點與起點不連通（無法到達），其最短路徑距離應標記為 `-1`。
- 最終結果必須依節點編號由 $1$ 到 $n$ 的順序輸出，但**排除起點 $s$ 本身**。

---

## 解題口訣

> **口訣:** 建圖先去重保留最小權邊, 用 Min-Heap 每次彈出當前最近節點做鬆弛, 並以 d > dist[u] 懶惰丟棄過期狀態.

---

## 3. 函式簽名與參數規格 (Function Signature & Parameters)

```go
func ShortestReach(nodeCount int, edges [][]int, startNode int) []int
```

- **輸入參數**：
    - `nodeCount` (`int`)：節點總數（編號 $1$ 至 $nodeCount$）。
    - `edges` (`[][]int`)：邊清單，每個元素為 `[fromNode, toNode, weight]`，其中為端點編號與非負邊權重。
    - `startNode` (`int`)：起始節點編號 ($1 \le startNode \le nodeCount$)。
- **回傳值**：
    - `[]int`：長度為 $n - 1$ 的整數切片，依序為節點 $1, 2, \dots, n$（不含 $s$）到起點 $s$ 的最短距離。

---

## 4. 範例演示與圖解 (Example Walkthrough)

### 範例輸入

- 節點數 $n = 4$，邊清單 $edges = [[1, 2, 24], [1, 4, 20], [3, 1, 3], [4, 3, 12]]$
- 起點 $s = 1$

### 圖形拓撲結構

```mermaid
graph LR
    N1["Node 1 (Start)"]
    N2["Node 2"]
    N3["Node 3"]
    N4["Node 4"]

    N1 ---|24| N2
    N1 ---|3| N3
    N1 ---|20| N4
    N3 ---|12| N4
```

### 逐步演練 (Step-by-step Execution)

1. **初始化**：$dist = [\infty, 0, \infty, \infty, \infty]$，優先佇列推入 $(node: 1, dist: 0)$。
2. **走訪節點 1**：
    - 鬆弛節點 2：$0 + 24 = 24 < \infty \implies dist[2] = 24$
    - 鬆弛節點 3：$0 + 3 = 3 < \infty \implies dist[3] = 3$
    - 鬆弛節點 4：$0 + 20 = 20 < \infty \implies dist[4] = 20$
3. **走訪節點 3 (目前最小距離 3)**：
    - 檢查鄰居 4：$dist[3] + 12 = 3 + 12 = 15 < dist[4] (20)$，成功鬆弛！更新 $dist[4] = 15$。
4. **走訪節點 4 (目前最小距離 15)**：無法再鬆弛其他節點。
5. **走訪節點 2 (目前最小距離 24)**：無未訪問之更短路徑。
6. **結果輸出**：節點 2, 3, 4 的距離為 `[24, 3, 15]`。

---

## 5. 資料規模與極端邊界條件 (Constraints & Edge Cases)

| 參數                    | 數值範圍                       | 備註與考量                                                            |
| ----------------------- | ------------------------------ | --------------------------------------------------------------------- |
| 節點數 $n$              | $2 \le n \le 3000$             | $V \le 3000$                                                          |
| 邊數 $m$                | $1 \le m \le \frac{n(n-1)}{2}$ | 接近稠密圖時 $E \approx 4.5 \times 10^6$                              |
| 邊權重 $w$              | $1 \le w \le 10^5$             | 最長路徑不超過 $3000 \times 10^5 = 3 \times 10^8$，未溢出 32-bit 整數 |
| 重邊 (Duplicate Edges)  | 兩節點間可能有多條連線         | 必須只保留**最小權重**邊，否則將浪費無效鬆弛                          |
| 自環 (Self-Loops)       | $u = v$                        | 不影響最短路徑，建圖時直接過濾                                        |
| 孤立節點 (Disconnected) | 某些節點無法連通               | 需正確回傳 `-1`                                                       |

---

## 6. 暴力法瓶頸與 TLE 失敗剖析 (Why Naive Approach Fails)

- **陣列線性搜尋最小距離 (Naive Dijkstra $O(V^2)$)**：
  若在稠密圖（$m \approx 4.5 \times 10^6$）下採用鄰接矩陣與無堆優化掃描，內層尋找最小距離頂點需耗費 $O(V)$，總時間為 $O(V^2 + E)$。在多筆測試資料 (Multiple Test Cases) 時累積操作將觸發 HackerRank 的 2 秒執行時限。
- **未去重之鄰接表爆炸**：
  若輸入包含大量重複邊，未在建圖階段壓縮至最小權重，堆積在 Priority Queue 中的無效元素會成倍暴增，導致常數過大甚至 Memory Limit Exceeded (MLE)。

---

## 7. 最優演算法推導與不變量 (Optimal Solution & Proof)

### 貪婪選擇性質 (Greedy Choice Property)

Dijkstra 演算法的不變量 (Loop Invariant)：**每當自 Min-Heap 彈出具有當前最小臨時距離的頂點 $u$ 時，該頂點的最短路徑距離已確定，後續絕不可能透過其他路徑獲得更小的距離**（因所有邊權皆為非負值 $w \ge 0$）。

### 演算法流程與核心優化

1. **Adjacency Map 去重**：使用 `map[int]int` 暫存鄰接關係，若已存在該鄰居邊，僅更新最小值。
2. **Min-Heap 維護**：
    - 佇列元素：`pqItem{node, dist}`。
    - 彈出元素後，若 `d > dist[u]` 則代表此節點已被更短路徑更新過，直接 `continue`（延遲刪除 Lazy Deletion）。
3. **時間與空間複雜度**：
    - **時間複雜度**：$O((V + E) \log V)$。每個頂點最多入隊一次其鄰邊鬆弛次數，堆操作耗時 $O(\log V)$。
    - **空間複雜度**：$O(V + E)$，用於存儲鄰接表與距離陣列。

---

## 8. 面試常見陷阱與 Corner Cases

- ⚠️ **起點不輸出**：題目要求輸出排除起點 $s$，不可將起點的 `0` 包含在回傳切片內。
- ⚠️ **重邊覆蓋陷阱**：若輸入中有 `1 2 10` 後續又出現 `1 2 5`，若直接覆蓋則無誤；但若先給 `1 2 5` 再給 `1 2 10`，若未判斷 `w < curr` 則會誤用較大的 10。
- ⚠️ **自環處理**：$u = v$ 時若邊權為正值，可能影響度數統計，建圖應直接忽略。

---

## 9. 面試延伸追問 (Follow-up Questions)

1. **若邊權可能為負數，該如何處理？**
    - 需改用 **SPFA (Shortest Path Faster Algorithm)** 或 **Bellman-Ford 演算法** ($O(VE)$)；若存在負權環 (Negative Weight Cycle)，需檢測無窮鬆弛。
2. **若要求重建從 $s$ 到各頂點的具體路徑 (Path Reconstruction)？**
    - 在鬆弛成功時額外維護一個 `parent[v] = u` 陣列，最後自目標節點回溯至 $s$ 並翻轉陣列即可。
