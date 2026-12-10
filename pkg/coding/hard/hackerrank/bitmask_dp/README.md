---
platform: hackerrank
level: hard
time_complexity: easy O(N!) -> hard O(N x N x 2^N)
space_complexity: easy O(N) -> hard O(N x 2^N)
---

# Bitmask Dynamic Programming (State Compression DP)

## 1. 題目背景與 HackerRank 來源

- **HackerRank 類別**：Dynamic Programming / Bit Manipulation / NP-Hard Optimizations
- **難度分級**：Hard / Advanced
- **業務場景**：外送車隊多點配送最短路徑路徑規劃、專案人力資源與任務指派最佳化 (Hungarian Algorithm 替代方案)、電路板打孔機最佳鑽孔移動軌跡。

---

## 2. 題目完整描述 (Problem Statement)

本模組收錄狀態壓縮動態規劃 (Bitmask DP) 最具代表性的兩大經典難題：

### 問題一：旅行推銷員問題 (Traveling Salesperson Problem, TSP)

給定 $n$ 座城市（編號 $0$ 至 $n - 1$）以及城市間的距離矩陣 $dist$，其中 $dist[i][j]$ 代表從城市 $i$ 直達城市 $j$ 的花費或距離。
請尋找一條旅行路徑，滿足：

1. 從城市 $0$ 出發。
2. 恰好經過其他所有城市各一次。
3. 最終返回起點城市 $0$。
   計算出完成整趟旅程的**最小總花費（最短漢米爾頓迴路）**。

### 問題二：最小成本任務指派 (Min-Cost Assignment)

給定 $n$ 位工人與 $n$ 項工作，已知矩陣 $cost[i][j]$ 表示指派工人 $i$ 執行工作 $j$ 的成本。
每位工人必須恰好負責一項工作，且每項工作只能由一位工人執行。求將所有工作指派完畢的**最小總成本**。

---

## 解題口訣

> **口訣:** 用二進位 mask 壓縮已訪集合, TSP 以 dp[mask][u] 枚舉下一城最後補回起點邊, 任務指派靠 OnesCount(mask) 對應工人壓成一維.

---

## 3. 函式簽名與參數規格 (Function Signature & Parameters)

```go
func TSP(dist [][]int) int
func MinCostAssignment(cost [][]int) int
```

- **輸入參數**：
    - `dist` (`[][]int`)：$n \times n$ 的非負距離矩陣。
    - `cost` (`[][]int`)：$n \times n$ 的工作指派花費矩陣。
- **回傳值**：
    - `int`：最小花費。若無法連通或形成合法迴路，則回傳 `-1`。

---

## 4. 範例演示與圖解 (Example Walkthrough)

### TSP 4 城市範例

距離矩陣：

```
       0   1   2   3
  0 [  0, 10, 15, 20 ]
  1 [ 10,  0, 35, 25 ]
  2 [ 15, 35,  0, 30 ]
  3 [ 20, 25, 30,  0 ]
```

### 最佳路徑分析

- 嘗試路徑 $0 \to 1 \to 3 \to 2 \to 0$：
  $$\text{Cost} = dist[0][1] + dist[1][3] + dist[3][2] + dist[2][0] = 10 + 25 + 30 + 15 = 80$$
- 嘗試路徑 $0 \to 2 \to 1 \to 3 \to 0$：
  $$\text{Cost} = 15 + 35 + 25 + 20 = 95$$
- 窮舉驗證可知，最小可能迴路成本為 **80**。

```mermaid
graph LR
    C0["City 0 (Start/End)"]
    C1["City 1"]
    C2["City 2"]
    C3["City 3"]

    C0 -->|10| C1
    C1 -->|25| C3
    C3 -->|30| C2
    C2 -->|15| C0
```

---

## 5. 為什麼暴力排列會引發宇宙級運算崩潰？(Factorial Explosion)

- **暴力枚舉全排列 ($O(n!)$)**：
    - 城市間拜訪順序的全排列為 $n!$。
    - 當 $n = 4$ 時，$4! = 24$ 次計算，瞬間完成。
    - 當 $n = 10$ 時，$10! \approx 3.6 \times 10^6$，勉強在 1 秒內。
    - 當 $n = 18$ 時：
      $$18! \approx 6.4 \times 10^{15} \text{ 次運算}$$
      若電腦每秒執行 $10^9$ 次運算，暴力法需要 **74 天**才能算完一筆測試資料！
- **狀態壓縮 DP 優化 ($O(n^2 2^n)$)**：
    - 當 $n = 18$ 時：
      $$2^{18} \times 18^2 = 262,144 \times 324 \approx 8.5 \times 10^7 \text{ 次運算}$$
      在 Go 語言中僅需 **約 80~120ms** 即可精確求出最佳解！

---

## 6. 狀態設計與位元運算轉移 (Bitmask State Transitions)

### TSP 轉移方程式

- **狀態定義**：$dp[mask][u]$
    - `mask`：一個 $n$ 位元的二進位數，若第 $i$ 位為 1，表示城市 $i$ 已經被拜訪過。
    - `u`：目前推銷員正停留在城市 $u$。
- **轉移過程**：對於目前狀態 $(mask, u)$，枚舉下一個未拜訪的城市 $v$（即 $(mask \ \& \ (1 \ll v)) == 0$）：
  $$nextMask = mask \mid (1 \ll v)$$
  $$dp[nextMask][v] = \min(\, dp[nextMask][v],\; dp[mask][u] + dist[u][v] \,)$$
- **迴路閉合 (Closing the Cycle)**：遍歷最後停留在所有 $u > 0$ 的全滿狀態 $mask = (1 \ll n) - 1$，加上返回起點 $0$ 的邊：
  $$Answer = \min_{1 \le u < n} (\, dp[(1 \ll n) - 1][u] + dist[u][0] \,)$$

### 任務指派轉移方程式

- 利用 `worker = bits.OnesCount(mask)`：目前已分配的工作數量恰好等於下一位待分配工人的索引。
- 狀態維度直接降為**一維** $dp[mask]$（大小為 $2^n$）：
  $$dp[mask \mid (1 \ll j)] = \min(\, dp[mask \mid (1 \ll j)],\; dp[mask] + cost[worker][j] \,)$$

---

## 7. 複雜度深入分析 (Complexity Analysis)

- **TSP 複雜度**：
    - 狀態總數：$2^n \times n$。
    - 每個狀態的轉移分支數：至多 $n$。
    - 總時間複雜度：$O(n^2 2^n)$。
    - 空間複雜度：$O(n 2^n)$（當 $n = 18$ 時，陣列佔用約 $262,144 \times 18 \times 4 \text{ bytes} \approx 18.8 \text{ MB}$）。
- **任務指派複雜度**：
    - 狀態總數：$2^n$。
    - 每個狀態轉移分支數：$n$。
    - 總時間複雜度：$O(n 2^n)$。
    - 空間複雜度：$O(2^n)$（當 $n = 18$ 時僅需約 $1 \text{ MB}$）。

---

## 8. 面試常見陷阱與 Corner Cases

- ⚠️ **非連通圖或無合法迴路**：若某些城市間不可達（邊權為無窮大），可能無法訪問所有城市。必須使用防溢位無窮大（如 `math.MaxInt32 / 2`）並在最終檢查是否大於等於無窮大，回傳 `-1`。
- ⚠️ **起點位元強制固定**：推銷員固定由城市 0 出發，因此外層迴圈中所有合法的 `mask` 其第 0 位必須為 1（即 `(mask & 1) != 0`），忽略不含城市 0 的無效狀態，節省一半常數時間。

