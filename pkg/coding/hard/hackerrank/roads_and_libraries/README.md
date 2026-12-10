---
platform: hackerrank
level: hard
time_complexity: easy O(V x V) -> hard O(V + E)
space_complexity: easy O(V x V) -> hard O(V + E)
---

# Roads and Libraries (Graph Traversal & Connected Components)

## 1. 題目背景與 HackerRank 來源

- **HackerRank 類別**：Graph Theory / Breadth-First Search / Disjoint Set Union
- **難度分級**：Medium / Intermediate
- **業務場景**：基礎設施投資最小化（在城市中建置基地台 vs 鋪設光纖線路）、災後重建通訊網成本決策。

---

## 2. 題目完整描述 (Problem Statement)

某個國家有 $n$ 座城市（編號 $1$ 至 $n$），原本城市間的道路在災害中全部損毀。政府有兩個選擇：

1. 在任何城市建造一座全新圖書館，單座圖書館的建造成本為 $c_{lib}$。
2. 修復一條連接城市 $u$ 與城市 $v$ 的雙向道路，單條道路的修復成本為 $c_{road}$。

居民只要符合以下條件之一，即可使用圖書館：

- 居民所在的城市建有圖書館。
- 居民所在的城市可藉由已修復的一條或多條道路，連通至任何建有圖書館的城市。

請計算讓**所有城市的居民皆能使用圖書館的最小總成本**。

---

## 解題口訣

> **口訣:** 圖書館比路便宜就直接每城蓋一座; 否則找每個大小為 k 的連通分量, 各蓋 1 座圖書館加上 k-1 條生成樹道路.

---

## 3. 函式簽名與參數規格 (Function Signature & Parameters)

```go
func RoadsAndLibraries(cityCount int, costLib int, costRoad int, roadPairs [][]int) int64
```

- **輸入參數**：
    - `cityCount` (`int`)：城市總數量。
    - `costLib` (`int`)：建造一座圖書館的花費。
    - `costRoad` (`int`)：修復一條雙向道路的花費。
    - `roadPairs` (`[][]int`)：可修復道路的二維陣列，每個元素為 `[cityA, cityB]`。
- **回傳值**：
    - `int64`：最小總花費。因 $n, c_{lib}, c_{road}$ 均可達 $10^5$，總花費最高可達 $10^{10}$，必須以 64-bit 整數回傳。

---

## 4. 範例演示與圖解 (Example Walkthrough)

### 範例情境

- 城市數 $n = 6$，$c_{lib} = 2$，$c_{road} = 5$
- 可修復道路：`[[1, 3], [3, 4], [2, 4], [1, 2], [2, 3], [5, 6]]`

```mermaid
graph LR
    subgraph Component1["連通分量 1"]
        C1["City 1"] --- C3["City 3"]
        C1 --- C2["City 2"]
        C1 --- C4["City 4"]
        C2 --- C3
        C2 --- C4
        C3 --- C4
    end

    subgraph Component2["連通分量 2"]
        C5["City 5"] --- C6["City 6"]
    end
```

### 決策分析

1. **比較邊界條件**：$c_{lib} = 2 \le c_{road} = 5$。
2. 因為在每座城市蓋圖書館的成本比修路還便宜（$2 < 5$），所以修復任何道路都是浪費資金！
3. 最優決策為在全部 6 座城市各自直接興建圖書館：
   $$\text{Total Cost} = 6 \times c_{lib} = 6 \times 2 = 12$$

### 反例情境（若 $c_{lib} = 5$, $c_{road} = 1$）

1. 此時 $c_{lib} > c_{road}$，連通的城市群內部應盡可能修路。
2. 全圖拆解為兩個獨立的連通分量：
    - 分量 1：節點 $\{1, 2, 3, 4\}$（大小 $k_1 = 4$）$\implies 1 \text{ 圖書館} + (4 - 1) \text{ 條路} = 5 + 3 \times 1 = 8$。
    - 分量 2：節點 $\{5, 6\}$（大小 $k_2 = 2$）$\implies 1 \text{ 圖書館} + (2 - 1) \text{ 條路} = 5 + 1 \times 1 = 6$。
3. 總成本：$8 + 6 = 14$（對比全部蓋圖書館的 $6 \times 5 = 30$，大幅節省）。

---

## 5. 資料規模與極端邊界條件 (Constraints & Edge Cases)

| 參數                            | 數值範圍                                   | 備註與考量                                        |
| ------------------------------- | ------------------------------------------ | ------------------------------------------------- |
| 城市數 $n$                      | $1 \le n \le 10^5$                         | 頂點規模較大，需線性或近線性解法                  |
| 道路候選數 $m$                  | $0 \le m \le \min(10^5, \frac{n(n-1)}{2})$ | 可能為完全不連通（$m = 0$）                       |
| 成本 $c_{lib}, c_{road}$        | $1 \le c_{lib}, c_{road} \le 10^5$         | 必須使用 `int64` 進行成本累加                     |
| 圖中可能存在環 (Cycles)         | 道路網中可能有多餘環路                     | 每個連通分量只需生成樹邊數（$k - 1$），環路邊忽略 |
| 孤立頂點 (Single Isolated City) | 某些城市完全沒有任何邊連接                 | 視為大小為 1 的連通分量，必須蓋 1 座圖書館        |

---

## 6. 最優解核心推導與數學證明 (Mathematical Justification)

### 情況一：$c_{lib} \le c_{road}$

假設某個連通分量有 $k$ 座城市，若使用修路連通方式，需蓋至少 1 座圖書館並修復 $k - 1$ 條路：
$$Cost_{\text{hybrid}} = c_{lib} + (k - 1) c_{road} = c_{lib} + (k - 1) c_{road}$$
若全部直接蓋圖書館：
$$Cost_{\text{all\_lib}} = k \cdot c_{lib} = c_{lib} + (k - 1) c_{lib}$$
由於 $c_{lib} \le c_{road}$，顯然 $(k - 1) c_{lib} \le (k - 1) c_{road}$，故 $Cost_{\text{all\_lib}} \le Cost_{\text{hybrid}}$。全蓋圖書館恆為全域最優解。

### 情況二：$c_{lib} > c_{road}$

每個獨立連通分量只要至少有一座圖書館，分量內的其他節點即可透過其生成樹 (Spanning Tree) 的 $k - 1$ 條邊相連：

- 每個分量分配 1 座圖書館是最少需求（無法少於 1 座，否則該分量無圖書館可達）。
- 生成樹邊數為 $k - 1$，多修任何一條邊都會形成環，徒增成本。
- 因此每個分量的最佳成本嚴格等於：$c_{lib} + (k - 1) \cdot c_{road}$。

---

## 7. 複雜度深入分析 (Complexity Analysis)

- **時間複雜度**：$O(V + E)$
    - 邊界檢查：$O(1)$。
    - 建構鄰接表：$O(E)$。
    - BFS / DFS 走訪全圖找連通分量：每個頂點與每條邊恰好訪問一次，$O(V + E)$。
    - 在 $V, E \le 10^5$ 規模下，執行時間約 5~15ms，遠低於時限。
- **空間複雜度**：$O(V + E)$
    - 鄰接表 `adj` 與訪問標記 `visited` 各佔 $O(V + E)$ 空間。

---

## 8. 面試常見陷阱與 Corner Cases

- ⚠️ **整數溢位 (Integer Overflow)**：在 Go 中若以 32-bit `int` 進行 `n * cLib`，在極端情況 $10^5 \times 10^5 = 10^{10}$ 會直接溢位為負數，運算前必須轉為 `int64`。
- ⚠️ **忘記考慮孤立城市**：若僅針對 `cities` 中出現的節點做統計，會遺漏沒有出現在任何道路清單中的孤島城市。必須外層迴圈遍歷 $1$ 到 $n$。

---

## 9. 面試延伸追問 (Follow-up Questions)

1. **若每條道路的修復費用不同（不同邊不同權重 $w_e$）？**
    - 轉變為**最小生成森林問題 (Minimum Spanning Forest with Threshold)**。使用 **Kruskal's Algorithm**，將所有邊權重依由小到大排序，但只採納權重小於 $c_{lib}$ 的邊，其餘連通分量各建一座圖書館。

---

## 10. 相關演算法與題目關聯 (Related Problems)

- [Number of Islands (LC-200)](../../leetcode/number_of_islands/README.md)：探討無向圖/網格圖的連通分量計算，對比本題以 DFS/BFS 走訪圖邊，該題展示了透過並查集 (Union-Find) 進行 row-major 線性掃描合併連通塊的高效解法。

