---
platform: general
level: easy
company: visa
time_complexity: easy O(N x log M) -> hard O(N x log M)
space_complexity: O(1)
---

# Alternating Parity Operations via Division

- Company: visa (CodeSignal OA Tasks 3/4 / Technical Assessment), platform: general, level: medium
- Business analogy: In a dual-channel high-frequency transaction dispatcher (e.g. VisaNet ingress channel routing), incoming request batches must alternate between Even-channel and Odd-channel pipelines (`E, O, E, O...` or `O, E, O, E...`) to prevent pipeline buffer saturation. When an incoming stream has adjacent packets on the same parity channel, we apply rate-halving (integer division by 2, `x = floor(x/2)`) until its parity flips. The goal is to determine the minimum number of division operations required to achieve strict alternating parity across all adjacent elements.

## Problem

You are given an integer slice `arr` of size $N$:

- In one operation, you may choose any element `arr[i]` and replace it with $\lfloor \text{arr}[i] / 2 \rfloor$.
- An element can be divided zero or multiple times.
- The objective is to make all adjacent elements have different parities (i.e. $\text{arr}[i] \pmod 2 \neq \text{arr}[i+1] \pmod 2$ for all $0 \le i < N-1$).

Return the **minimum number of operations** needed to achieve this. If it is impossible, return `-1`.

```go
func CalculateMinParityOperations(arr []int) int
func CountDivisionsToParity(value int, targetParity int) (int, bool)
```

### Constraints

- $1 \le N \le 10^5$
- $0 \le \text{arr}[i] \le 10^9$

### Evaluation Flow

```mermaid
flowchart TD
    Start["Receive Transaction Array arr"] --> CheckLen{"len(arr) <= 1?"}
    CheckLen -- Yes --> Zero["Return 0 operations"]
    CheckLen -- No --> TryPatterns["Evaluate Both Interleaving Templates"]

    subgraph Template0["Template 0: Start with Even (0)"]
        T0["Position i: Target Parity = i % 2"] --> S0["Simulate divisions for each element"]
    end

    subgraph Template1["Template 1: Start with Odd (1)"]
        T1["Position i: Target Parity = (i + 1) % 2"] --> S1["Simulate divisions for each element"]
    end

    TryPatterns --> Template0
    TryPatterns --> Template1
    Template0 --> SelectMin{"Both valid?"}
    Template1 --> SelectMin
    SelectMin -- "Both valid" --> MinOps["Return min(Cost0, Cost1)"]
    SelectMin -- "Only one valid" --> PickOne["Return valid cost"]
    SelectMin -- "Neither valid" --> Fail["Return -1"]
```

### Worked Example: `arr = [4, 6, 8]`

1. **Target Template 0: `[Even, Odd, Even]` (Parities: `[0, 1, 0]`)**
    - Index 0: `val = 4`, parity is `0` (even). Target is `0`. Operations: `0`.
    - Index 1: `val = 6`, parity is `0` (even). Target is `1` (odd).
        - Step 1: $6 / 2 = 3$ (parity is `1`). Operations: `1`.
    - Index 2: `val = 8`, parity is `0` (even). Target is `0`. Operations: `0`.
    - Total Cost for Template 0 = $0 + 1 + 0 = 1$. Resulting array: `[4, 3, 8]`.

2. **Target Template 1: `[Odd, Even, Odd]` (Parities: `[1, 0, 1]`)**
    - Index 0: `val = 4` $\rightarrow$ $4/2 = 2$ $\rightarrow$ $2/2 = 1$ (odd). Operations: `2`.
    - Index 1: `val = 6` (even). Target is `0`. Operations: `0`.
    - Index 2: `val = 8` $\rightarrow$ $8/2 = 4 \rightarrow 2 \rightarrow 1$ (odd). Operations: `3`.
    - Total Cost for Template 1 = $2 + 0 + 3 = 5$. Resulting array: `[1, 6, 1]`.

Minimum operations = $\min(1, 5) = 1$.

## 解題口訣

> **口訣:** 交替奇偶只有 "偶奇偶..." 與 "奇偶奇..." 兩種目標模板, 分別計算各元素不斷除以 2 直到翻轉成目標奇偶的步數並取兩模板總和最小值.
