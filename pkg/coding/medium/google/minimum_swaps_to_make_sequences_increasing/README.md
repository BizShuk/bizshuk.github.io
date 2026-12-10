---
platform: leetcode
level: medium
company: google
number: LC-801
time_complexity: easy O(2^N x N) -> hard O(N)
space_complexity: easy O(N) -> hard O(1)
---

# Minimum Swaps to Make Sequences Increasing (嚴格遞增最小交換次數)

> **商業類比**: 兩條並行生產線 (主線 A / 備援線 B) 在每個工位可以互換產出, 求最少互換次數, 讓兩條線的產出序號同時嚴格遞增.

## Problem

給定長度皆為 $N$ 的整數陣列 `sequenceA` 與 `sequenceB`. 在任意位置 $i$ 可以交換 `sequenceA[i]` 與 `sequenceB[i]`. 求讓兩陣列同時 **嚴格遞增** 的最小交換次數. 題目保證必定有解.

### Signature

```go
func MinSwapsToIncrease(sequenceA []int, sequenceB []int) int
```

### Constraints

- $2 \le N \le 10^5$
- $0 \le \text{sequenceA}[i], \text{sequenceB}[i] \le 2 \times 10^5$ (原題); 本實作支援到 $10^9$
- 保證存在至少一種交換方案

### Worked Example

- `sequenceA = [1, 3, 5, 4]`, `sequenceB = [1, 2, 3, 7]`
- 交換位置 3 後: `A = [1, 3, 5, 7]`, `B = [1, 2, 3, 4]`
- 輸出: `1`

```mermaid
stateDiagram-v2
    direction LR
    state "i=0 keep=0 swap=1" as S0
    state "i=1 keep=0 swap=1" as S1
    state "i=2 keep=0 swap=2" as S2
    state "i=3 keep=2 swap=1 (best=1)" as S3
    S0 --> S1: inOrder + crossOrder
    S1 --> S2: inOrder only
    S2 --> S3: crossOrder only
```

## 解題口訣

> **口訣:** 每位只存 keep 與 swap 兩狀態; 同側遞增就沿用前狀態, 交叉遞增就反轉前狀態, 兩者皆成立取 min.

## Data Structures

| 資料結構 | 儲存內容 | 適用原因 | 操作成本 |
| --- | --- | --- | --- |
| `PairTransition` (兩個 `bool`) | 相鄰位置是否 `inOrder` (同側遞增) / `crossOrder` (交叉遞增) | 狀態轉移只依賴這兩個條件 | $O(1)$ 判定 |
| `SwapStateDP` (兩個 `int`) | `keep` / `swap`: 位置 $i$ 不交換 / 交換時前綴的最小次數 | 只依賴前一個位置, 可滾動壓成 $O(1)$ 空間 | $O(1)$ 轉移 |

## Solving Direction

1. 每個位置只有 `keep` / `swap` 兩種狀態, 而合法性只和前一個位置有關, 是典型的兩狀態狀態機 DP.
2. `inOrder` 成立時, 前後狀態一致即可: `keep <- keep`, `swap <- swap + 1`.
3. `crossOrder` 成立時, 前後狀態相反即可: `keep <- swap`, `swap <- keep + 1`.
4. 兩者同時成立必須取 `min`, 不能只走其中一條; 暴力枚舉 $2^N$ 種交換組合在 $N = 10^5$ 必定 TLE.

## Sub-problems

1. **相鄰合法性判定**: `PairTransition` (`pair_transition.go`), 由兩個相鄰位置算出 `inOrder` / `crossOrder`, $O(1)$.
2. **狀態機滾動轉移**: `SwapStateDP` (`swap_state_dp.go`), 以 `Advance` 吃下一個 `PairTransition` 更新 `keep` / `swap`, 每步 $O(1)$, 總計 $O(N)$.
3. **暴力基準 (oracle)**: `ExhaustiveSwapSolver` (`exhaustive_swap_solver.go`), 枚舉全部 $2^N$ 交換遮罩, 只用於小規模交叉驗證, $O(2^N \cdot N)$.

## Composition

`MinSwapSolver` (`minimum_swaps_to_make_sequences_increasing.go`) 逐一位置建立 `PairTransition`, 交給 `SwapStateDP` 推進, 最後取 `Best()`.

```mermaid
flowchart LR
    Entry["MinSwapSolver (entry)"] -->|"for each i >= 1"| Transition["PairTransition (pair_transition.go)"]
    Transition -->|"inOrder / crossOrder"| DP["SwapStateDP (swap_state_dp.go)"]
    DP -->|"Best() = min(keep, swap)"| Entry
    Oracle["ExhaustiveSwapSolver (tests only)"] -.->|"cross-check"| Entry
```

- **變體替換**: 若改成 "非嚴格遞增", 只需替換 `PairTransition` 的比較運算子 (`>` 改 `>=`), DP 不動.

## Edge Cases

- 同時滿足 `inOrder` 與 `crossOrder`: 必須取兩條轉移的 `min`.
- 只有 `crossOrder` 成立: `keep` 只能由前一個 `swap` 轉移而來.
- 已經嚴格遞增: 答案為 0.
- 第一個位置就需要交換才能讓後續合法 (例如 `[0,4,4,5,9]` / `[0,1,6,8,10]`).
- $N = 10^5$ 大規模輸入: 線性時間完成.
