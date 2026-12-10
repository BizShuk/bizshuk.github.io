---
platform: leetcode
level: hard
company: google
number: LC-1998
time_complexity: easy O(N x N x log M) -> hard O(M log log M + N log M + N log N)
space_complexity: easy O(N) -> hard O(M + N)
---

# GCD Sort of an Array (最大公因數連通分量排序)

> **商業類比**: 倉庫貨架上的貨物只能和 "共用同一種搬運規格 (質因數)" 的貨物互換位置, 判斷能否只靠合法互換把整排貨物排成由小到大.

## Problem

給定整數陣列 `nums`. 若 $\gcd(\text{nums}[i], \text{nums}[j]) > 1$, 可以交換 `nums[i]` 與 `nums[j]`, 次數不限. 判斷能否把 `nums` 排成非遞減序.

### Signature

```go
func GCDSort(nums []int) bool
```

### Constraints

- $1 \le N \le 3 \times 10^4$
- $2 \le \text{nums}[i] \le 10^5$ (原題); 本實作額外接受 `1` (與任何數的 GCD 都是 1, 無法移動)

### Worked Example

- `nums = [10, 5, 9, 3, 15]`, 排序後 `[3, 5, 9, 10, 15]`
- 質因數把所有值串成同一個連通分量, 輸出 `true`

```mermaid
graph LR
    V10["10"] --- P2["prime 2"]
    V10 --- P5["prime 5"]
    V5["5"] --- P5
    V15["15"] --- P5
    V15 --- P3["prime 3"]
    V9["9"] --- P3
    V3["3"] --- P3
```

## 解題口訣

> **口訣:** 質因數當橋樑, 用 SPF 篩表把數字跟它的質因數 Union 起來, 最後逐位檢查原陣列與排序後是否在同一連通分量.

## Data Structures

| 資料結構 | 儲存內容 | 適用原因 | 操作成本 |
| --- | --- | --- | --- |
| `[]int` smallest prime factor (SPF) 表 | 每個 $v \le M$ 的最小質因數 | 一次線性篩後, 任意值可在 $O(\log v)$ 內分解 | 建表 $O(M \log \log M)$ |
| `ds.UnionFind` (大小 $M + 1$) | 值與質因數節點的連通分量 | 交換具傳遞性, 可交換 = 同一分量 | 近似 $O(\alpha(M))$ |
| `[]int` 排序副本 | 目標位置的值 | 每個位置只需判斷原值與目標值是否同分量 | $O(N \log N)$ |

## Solving Direction

1. 交換具傳遞性: 只要原值與目標值落在同一連通分量, 就能透過一連串交換送到位.
2. 把 `質因數` 當作中繼節點: 值 $v$ 與它的每個質因數 union, 共享質因數的值自然連通.
3. 排序副本逐位比對 `Find(nums[i]) == Find(sorted[i])`, 任一位置不同分量即無解.
4. 兩兩求 GCD 要 $O(N^2 \log M)$, $N = 3 \times 10^4$ 時約 $10^{10}$ 次運算, 必定 TLE.

## Sub-problems

1. **質因數分解**: `SmallestPrimeFactorSieve` (`smallest_prime_factor_sieve.go`), 建 SPF 表並回傳某值的相異質因數, 建表 $O(M \log \log M)$, 單次分解 $O(\log v)$.
2. **值與質因數連通**: `FactorConnector` (`factor_connector.go`), 包裝 `ds.UnionFind`, 把值與其質因數 union, 每個值 $O(\log v \cdot \alpha)$.
3. **位置可達性比對**: `SortabilityChecker` (`sortability_checker.go`), 比對原陣列與排序副本每個位置是否同分量, $O(N \log N)$.
4. **暴力基準 (oracle)**: `PairwiseGCDChecker` (`pairwise_gcd_checker.go`), 以索引為節點兩兩求 GCD union, $O(N^2 \log M)$, 只供測試交叉驗證.

## Composition

`GCDSortSolver` (`gcd_sort_of_an_array.go`) 依最大值建 sieve, 把所有值接進 `FactorConnector`, 再交給 `SortabilityChecker` 判斷.

```mermaid
flowchart LR
    Entry["GCDSortSolver (entry)"] --> Sieve["SmallestPrimeFactorSieve"]
    Entry --> Connector["FactorConnector (ds.UnionFind)"]
    Sieve -->|"DistinctPrimes(value)"| Connector
    Entry --> Checker["SortabilityChecker"]
    Connector -->|"SameComponent(a, b)"| Checker
    Oracle["PairwiseGCDChecker (tests only)"] -.->|"cross-check"| Entry
```

- **變體替換**: 若交換條件改成 "有共同的某類因數" (例如共享奇質因數), 只需改 `FactorConnector` 接哪些因數節點.

## Edge Cases

- 已排序陣列: `true`.
- 只有一個元素: `true`.
- 含 `1`: `1` 自成一個分量, 只有原本就在正確位置時才可能為 `true`.
- 重複值: 同一值對應同一節點, 天然同分量.
- 互質的質數 (例如 `[5, 2, 6, 2]` 中的 5): 無法移動導致 `false`.
- $N = 3 \times 10^4$, 值上限 $10^5$ 的大規模輸入.
