---
platform: hackerrank
level: hard
time_complexity: easy O(Q x N) -> hard O((N + Q) log N)
space_complexity: easy O(N) -> hard O(N log N)
---

# Lowest Common Ancestor & Tree Distance (Binary Lifting)

## 1. 題目背景與 HackerRank 來源

- **HackerRank 類別**：Trees / Graph Theory / Binary Lifting / Online Queries
- **難度分級**：Medium-Hard / Advanced
- **業務場景**：組織架構上下級權責歸屬（尋找兩位員工的最近共同主管）、Git 版本控制分支分叉點檢索、通訊網路骨幹樹節點間最短跳數 (Hop Count) 計算。

---

## 2. 題目完整描述 (Problem Statement)

給定一棵具有 $n$ 個節點的無向無環樹（節點編號 $0$ 至 $n - 1$），指定一個根節點 $root$。
面對大規模的線上高頻查詢（Online Queries），系統必須在 $O(\log n)$ 內支援以下三大操作：

1. `LCA(nodeA, nodeB)`：回傳節點 $nodeA$ 與節點 $nodeB$ 的**最近公共祖先 (Lowest Common Ancestor)**。
2. `Distance(nodeA, nodeB)`：計算節點 $nodeA$ 與節點 $nodeB$ 之間的最短路徑距離（邊數）。
3. `KthAncestor(targetNode, stepCount)`：回傳節點 $targetNode$ 往根方向移動 $stepCount$ 步的第 $stepCount$ 代祖先節點。若該祖先超出樹的範圍（即深度不足 $stepCount$），則回傳 `-1`。

---

## 解題口訣

> **口訣:** 預處理倍增表 up[u][i] 存第 2^i 代祖先, 查詢先依深度差二進位跳齊, 再由大冪次往下同時逼近到 LCA 正下方.

---

## 3. 函式簽名與參數規格 (Function Signature & Parameters)

```go
type TreeLCA struct { ... }
func NewTreeLCA(nodeCount int, edges [][]int, rootNode int) *TreeLCA
func (tree *TreeLCA) LCA(nodeA, nodeB int) int
func (tree *TreeLCA) Distance(nodeA, nodeB int) int
func (tree *TreeLCA) KthAncestor(targetNode, stepCount int) int
```

- **輸入參數**：
    - `nodeCount` (`int`)：節點數量。
    - `edges` (`[][]int`)：無向邊清單，每項為 `[fromNode, toNode]`。
    - `rootNode` (`int`)：樹的根節點標號。
    - `nodeA`, `nodeB` (`int`)：欲查詢 LCA 或距離的目標節點。
    - `targetNode`, `stepCount` (`int`)：欲查詢祖先之節點與往上移動的步數。
- **回傳值**：
    - 各查詢分別回傳對應的節點標號或整數路徑長度。

---

## 4. 範例演示與圖解 (Example Walkthrough)

### 樹狀拓撲結構

```mermaid
graph TD
    N0["Node 0<br/>(root, depth=0)"]
    N1["Node 1<br/>(depth=1)"]
    N2["Node 2<br/>(depth=1)"]
    N3["Node 3<br/>(depth=2)"]
    N4["Node 4<br/>(depth=2)"]
    N5["Node 5<br/>(depth=2)"]
    N6["Node 6<br/>(depth=3)"]

    N0 --- N1
    N0 --- N2
    N1 --- N3
    N1 --- N4
    N2 --- N5
    N4 --- N6
```

### 查詢演練

1. `LCA(3, 6)`：
    - 節點 6 的深度為 3，節點 3 的深度為 2。
    - 先將 6 往上提升 1 步到達節點 4（深度變為 2）。
    - 此時節點 3 與 4 深度相同，兩者的父節點皆為 1。
    - 故 `LCA(3, 6) = 1`。
2. `Distance(3, 6)`：
    - 公式：$depth[3] + depth[6] - 2 \times depth[LCA(3, 6)]$
    - 數值：$2 + 3 - 2 \times 1 = 3$（路徑：$3 \to 1 \to 4 \to 6$）。
3. `KthAncestor(6, 2)`：
    - 節點 6 往上 2 步（$2^1 = 2$）：$up[6][1] = 1$。
    - 故回傳節點 `1`。

---

## 5. 倍增法核心數學推導 (Binary Lifting Mathematical Foundation)

### 二進位分解跳躍

任意正整數距離 $k$ 皆可唯一拆解為 2 的冪次總和：
$$k = 2^{b_0} + 2^{b_1} + \dots + 2^{b_m} \quad (b_0 < b_1 < \dots)$$
因此，移動 $k$ 步不需要連續走 $k$ 次，而是根據 $k$ 的二進位位元為 1 的位置進行大步跳躍！

### 狀態轉移與預處理

定義 `up[u][i]` 為節點 $u$ 的第 $2^i$ 代祖先（$2^i$ steps above $u$）：
$$up[u][0] = \text{parent}[u]$$
$$up[u][i] = up[\, up[u][i-1] \,][i-1] \quad (\forall i \ge 1)$$

- **解釋**：走 $2^i$ 步等於「先走 $2^{i-1}$ 步到達中繼節點，再從該中繼節點走 $2^{i-1}$ 步」。
- 表格維度：最大節點數 $N = 2 \times 10^5 < 2^{18}$，取 $maxLog = 20$ 足以覆蓋任何鏈狀退化樹。

---

## 6. 線上查詢流程與防禦設計 (Online Query Steps)

1. **等深對齊 (Equalizing Depths)**：
    - 設 $depth[u] \ge depth[v]$，差距為 $\Delta = depth[u] - depth[v]$。
    - 遍歷 $i$ 從 0 到 $maxLog - 1$：若 $(\Delta \gg i) \& 1 == 1$，則 $u \leftarrow up[u][i]$。
2. **同深檢查**：
    - 若此時 $u == v$，代表原本較深的節點本身就是另一個節點的子孫，直接回傳 $u$。
3. **倍增逼近 (Binary Lifting Search)**：
    - 從最高冪次 $i = maxLog - 1$ 往下遞減至 $0$：
    - 若 $up[u][i] \neq up[v][i]$，代表兩者的公共祖先還在更高處，兩者同時往上跳躍：$u \leftarrow up[u][i], v \leftarrow up[v][i]$。
    - 結束後，$u$ 與 $v$ 剛好停在 LCA 的正下方一階，因此 $up[u][0]$ 必為其最近公共祖先。

---

## 7. 複雜度深入分析 (Complexity Analysis)

- **預處理時間複雜度**：$O(n \log n)$
    - 單次 DFS 遍歷所有節點，為每個節點填充長度為 $\log n$ 的 `up` 陣列。
    - $2 \times 10^5 \times 20 \approx 4 \times 10^6$ 次運算，建樹耗時約 **15ms**。
- **單次查詢時間複雜度**：$O(\log n)$
    - 等深提升至多跳躍 $\log n$ 次，倍增逼近迴圈固定執行 20 次。
    - 面對 $2 \times 10^5$ 次查詢，總時間僅需約 **20~30ms**。
- **空間複雜度**：$O(n \log n)$
    - 陣列佔用空間：$n \times 20 \times 8 \text{ bytes} \approx 32 \text{ MB}$。

---

## 8. 面試常見陷阱與 Corner Cases

- ⚠️ **鏈狀退化樹 (Degenerate Bamboo Tree)**：若樹退化為一條直線，樸素的向上爬樹求 LCA 在單次查詢會退化為 $O(n)$，總查詢時間退化為 $O(q \times n) \approx 4 \times 10^{10}$ 導致超時。倍增法嚴格保證最壞情況下單次仍為 $O(\log n)$。
- ⚠️ **根節點的祖先越界**：在實作中，根節點 $root$ 的父節點應定義為自身（$up[root][0] = root$），使超出根部的跳躍安全停留在根節點，防止陣列索引越界。

---

## 9. 相關演算法與題目關聯 (Related Problems)

- [Lowest Common Ancestor of a Binary Tree (LC-236)](../../../medium/meta/lowest_common_ancestor_binary_tree/README.md)：探討在一般二元樹上單次查詢情境下的後序走訪分治法 ($O(N)$ 時間、$O(H)$ 空間) 與父指標走訪法，對比本題針對大規模線上高頻查詢所採用的倍增法 ($O(N \log N)$ 預處理、$O(\log N)$ 查詢)。

