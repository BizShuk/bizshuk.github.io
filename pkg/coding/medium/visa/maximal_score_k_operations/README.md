---
platform: leetcode
level: medium
company: visa
number: LC-2530
time_complexity: easy O(K x N) -> hard O(K log N + N)
space_complexity: O(N)
---

# Maximal Score After Applying K Operations

- Company: visa (HackerRank OA / Technical Assessment), platform: leetcode, number: LC-2530, level: hard
- Business analogy: In an automated credit card authorization and liquidity facility system, a bank maintains $N$ merchant credit lines represented by integer credit reserves `nums`. In each transaction settlement batch, the bank performs $k$ sequential withdrawals: it selects the credit facility with the currently largest available limit $x$, absorbs $x$ into its authorized liquidity total, and updates that credit facility's remaining limit with a tiered penalty/decay function $\lceil x / 3 \rceil$. To maximize authorized liquidity through the clearing window, determine the maximum total score achievable after $k$ operations.

## Problem

You are given a 0-indexed integer array `nums` and an integer `k`. You have a starting score of `0`.

In one operation:
1. Choose an index $i$ such that $0 \le i < \text{len(nums)}$.
2. Increase your score by `nums[i]`.
3. Replace `nums[i]` with $\lceil \text{nums}[i] / 3 \rceil$.

Return the **maximum possible score** you can attain after applying exactly $k$ operations.

The ceiling function $\lceil val \rceil$ is the smallest integer greater than or equal to $val$. For positive integers, $\lceil x / 3 \rceil = \lfloor (x + 2) / 3 \rfloor$.

Note: Return the answer as a 64-bit signed integer (`int64`) to prevent integer overflow.

```go
func MaxScoreKOperations(nums []int, k int) int64
```

### Constraints
- $1 \le \text{len(nums)}, k \le 10^5$
- $1 \le \text{nums}[i] \le 10^9$

### Liquidity Allocation Flow

```mermaid
flowchart TD
    Start["Initialize Credit Pool with nums"] --> Heapify["Heapify into MaxHeap in O(N)"]
    Heapify --> Loop{"Operations counter < k?"}
    Loop -- Yes --> Extract["Pop maximum element x from Credit Pool"]
    Extract --> Accumulate["score += x"]
    Accumulate --> CalcCeil["Calculate ceiling: (x + 2) / 3"]
    CalcCeil --> Reinsert["Push updated value back into MaxHeap"]
    Reinsert --> Loop
    Loop -- No --> ReturnScore["Return total accumulated score as int64"]
```

### Worked Example: `nums = [10, 10, 10, 10, 10]`, `k = 5`

- Operation 1: Pop `10`, `score = 10`, reinsert $\lceil 10/3 \rceil = 4$. Heap: `[10, 10, 10, 10, 4]`
- Operation 2: Pop `10`, `score = 20`, reinsert $\lceil 10/3 \rceil = 4$. Heap: `[10, 10, 10, 4, 4]`
- Operation 3: Pop `10`, `score = 30`, reinsert $\lceil 10/3 \rceil = 4$. Heap: `[10, 10, 4, 4, 4]`
- Operation 4: Pop `10`, `score = 40`, reinsert $\lceil 10/3 \rceil = 4$. Heap: `[10, 4, 4, 4, 4]`
- Operation 5: Pop `10`, `score = 50`, reinsert $\lceil 10/3 \rceil = 4$. Heap: `[4, 4, 4, 4, 4]`
- Final Score: `50`.

## 解題口訣

> **口訣:** 先將陣列建成 Max-Heap, 連續 `k` 次彈出當前最大值 `x` 累加至 `int64` 總分, 再把 `ceil(x / 3)` (即 `(x + 2) / 3`) 推回 Heap.
