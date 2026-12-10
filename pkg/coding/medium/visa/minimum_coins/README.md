---
platform: leetcode
level: medium
company: visa
number: LC-322
time_complexity: easy O(D^A) -> medium O(D x A) -> hard O(D x A)
space_complexity: easy O(A) -> hard O(A)
---

# Minimum Coins

- Company: visa (CodeChef Visa Interview Questions / Technical Assessment, Rating 1510), platform: leetcode, number: LC-322, level: medium
- Business analogy: In liquidity settlement and multi-currency treasury management, a clearing bank must settle cross-currency net debit obligations (`targetAmount`) by drawing upon pre-authorized credit tranches or treasury bond certificates in various discrete denominations (`coinDenominations`). Each certificate issued incurs administrative overhead and custody transaction fees. The treasury settlement engine must determine the absolute minimum number of liquidity certificates necessary to satisfy the debt balance, or return `-1` if no exact combination exists.

## Problem

You are given an integer array `coinDenominations` representing coins of different denominations and an integer `targetAmount` representing a total amount of money.

Return the **fewest number of coins** that you need to make up that amount. If that amount of money cannot be made up by any combination of the coins, return `-1`.

You may assume that you have an infinite number of each kind of coin.

```go
func MinimumCoins(coinDenominations []int, targetAmount int) int
```

### Constraints

- $1 \le \text{len(coinDenominations)} \le 12$
- $1 \le \text{coinDenominations}[i] \le 2^{31} - 1$
- $0 \le \text{targetAmount} \le 10^4$

### Architecture & Unbounded Knapsack Transition

```mermaid
flowchart TD
    subgraph Input["Input Data"]
        Coins["coinDenominations: [1, 2, 5]"]
        Target["targetAmount: 11"]
    end
    subgraph DPTable["1D Tabulation dp[0..targetAmount]"]
        Base["dp[0] = 0"]
        Iter["For amount from 1 to 11:"]
        Trans["dp[amount] = min_{coin} (dp[amount - coin] + 1)"]
    end
    Input --> DPTable
    DPTable --> Result["dp[11] = 3 (5 + 5 + 1)"]
```

### Worked Examples

- `coinDenominations = [1, 2, 5]`, `targetAmount = 11`:
  - $11 = 5 + 5 + 1$ (3 coins).
  - Output: `3`.

- `coinDenominations = [2]`, `targetAmount = 3`:
  - Impossible to make odd amount 3 with only denomination 2.
  - Output: `-1`.

- `coinDenominations = [1]`, `targetAmount = 0`:
  - 0 coins required for amount 0.
  - Output: `0`.

## 解題口訣

> **口訣:** 完全背包一維 DP: 設 `dp[0] = 0` 其餘初始化為 `amount + 1`, 由小到大枚舉目標金額並嘗試每種硬幣轉移 `dp[i] = min(dp[i], dp[i - coin] + 1)`, 若仍大於 `amount` 回傳 `-1`.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `CoinChangeSolver` | `dp []int` slice of length `targetAmount + 1` | Tabulates the minimal coin count for all sub-amounts | $O(D \times A)$ time, $O(A)$ space |

## Solving Direction

- A greedy approach (always choosing the largest available coin) fails on non-canonical currency systems. For instance, with `coins = [1, 3, 4]` and `amount = 6`, greedy picks $4 + 1 + 1$ (3 coins), whereas optimal is $3 + 3$ (2 coins).
- Dynamic Programming (Unbounded Knapsack) guarantees optimality:
  - Let `dp[i]` be the minimum coins needed to make amount `i`.
  - Base case: `dp[0] = 0`.
  - Initialize `dp[1..targetAmount]` to sentinel infinity value `targetAmount + 1`.
  - Recurrence:
    $$\text{dp}[i] = \min_{\text{coin} \in \text{coinDenominations}, \text{coin} \le i} (\text{dp}[i - \text{coin}] + 1)$$
  - If `dp[targetAmount] > targetAmount`, return `-1`; otherwise return `dp[targetAmount]`.
- Time complexity: $O(D \times A)$ where $D$ is denomination count and $A$ is `targetAmount`. Auxiliary space: $O(A)$.

## Sub-problems

1. Unbounded knapsack dynamic programming solver -> `coin_change_solver.go` (`CoinChangeSolver`), $O(D \times A)$ time, $O(A)$ space.
2. Entry point exposing judge API -> `minimum_coins.go` (`MinimumCoins`), $O(D \times A)$.

## Composition

```mermaid
flowchart TD
    Client["Client / Judge API"] --> Entry["MinimumCoins (Entry Point)"]
    Entry --> Solver["CoinChangeSolver.Solve"]
    Solver --> DPInit["Initialize dp[0..targetAmount] with Inf"]
    DPInit --> Loop["Sweep subAmounts 1 to targetAmount"]
    Loop --> Transition["Evaluate allowable coin transitions"]
    Transition --> FinalCheck{"dp[targetAmount] > targetAmount?"}
    FinalCheck -->|Yes| NegOne["Return -1 (Impossible)"]
    FinalCheck -->|No| OptimalAns["Return dp[targetAmount]"]
```

## Edge Cases

- `targetAmount = 0`: returns `0`.
- Impossible target (`coins = [2]`, `targetAmount = 3`): returns `-1`.
- Large target amount with single coin 1: returns exact amount.
- Target amount smaller than any coin (`coins = [5, 10]`, `targetAmount = 3`): returns `-1`.
- Coins array containing coins larger than `targetAmount`: safely skipped.
