---
platform: hackerrank
level: easy
company: govtech
number: LC-724
time_complexity: easy O(N x N) -> hard O(N)
space_complexity: easy O(N) -> hard O(1)
---

# Pivot Index

- Business analogy: In a distributed ledger or budget reconciliation pipeline, a sequence of signed ledger adjustments must be split at a single checkpoint index where the cumulative balance strictly before the checkpoint equals the cumulative balance strictly after it.

## Problem

Given an integer array `ledgerValues`, find the leftmost index `pivotIndex` where the sum of all elements strictly to its left equals the sum of all elements strictly to its right.

- **Conditions**:
  - If `pivotIndex == 0`, the left sum is `0`.
  - If `pivotIndex == len(ledgerValues) - 1`, the right sum is `0`.
  - If multiple pivot indices exist, return the **leftmost** one.
  - If no such index exists, return `-1`.
- **Flow**:
  1. Compute `totalSum` of all elements in `ledgerValues`.
  2. Maintain a running `leftSum` starting at `0`.
  3. At each index `idx`, compute `rightSum = totalSum - leftSum - ledgerValues[idx]`.
  4. Return `idx` on the first match where `leftSum == rightSum`; otherwise add `ledgerValues[idx]` to `leftSum`.
- **What It Looks For**: The integer `pivotIndex` (0-based), or `-1` if no equilibrium index exists.

### Signature

```go
func PivotIndex(ledgerValues []int) int
```

### Constraints

- $1 \le \text{len}(\text{ledgerValues}) \le 10^4$
- $-1000 \le \text{ledgerValues}[i] \le 1000$

### Worked Example

Input: `ledgerValues = [1, 7, 3, 6, 5, 6]` (`totalSum = 28`)

```mermaid
flowchart LR
    S0["idx 0 (val=1): left=0, right=27"] --> S1["idx 1 (val=7): left=1, right=20"]
    S1 --> S2["idx 2 (val=3): left=8, right=17"]
    S2 --> S3["idx 3 (val=6): left=11, right=11 -> MATCH"]
```

- At `idx = 3`, `leftSum = 1 + 7 + 3 = 11` and `rightSum = 28 - 11 - 6 = 11`.
- Output: `3`.

## 解題口訣

> **口訣:** 先算總和 totalSum, 再由左向右掃描維護 leftSum; 若 leftSum == totalSum - leftSum - val 就回傳當前索引, 否則把 val 加進 leftSum.

## Sub-problems

1. Equilibrium prefix-suffix scan -> `equilibrium_scanner.go` (`EquilibriumScanner`), $O(N)$ time, $O(1)$ space.
2. Entry point exposing judge API -> `pivot_index.go` (`PivotIndex`), $O(N)$ time, $O(1)$ space.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `EquilibriumScanner` | Scalar `totalSum` and `leftSum` | Avoids allocating prefix/suffix arrays by deriving `rightSum` algebraically | $O(N)$ time, $O(1)$ space |

## Solving Direction

- A naive approach recomputes left and right sums for every index in $O(N^2)$ time, or stores prefix/suffix arrays in $O(N)$ space.
- Because `totalSum = leftSum + ledgerValues[idx] + rightSum` is invariant at every index, knowing `totalSum` and `leftSum` determines `rightSum` in $O(1)$ time.
- Scanning left-to-right naturally guarantees returning the leftmost valid pivot index.

## Composition

```mermaid
flowchart LR
    Client["Client / Judge API"] --> Entry["PivotIndex (Entry Point)"]
    Entry --> Scanner["EquilibriumScanner.FindPivotIndex"]
    Scanner --> Result["Leftmost Pivot Index or -1"]
```

## Edge Cases

- Single element `[5]`: `leftSum = 0`, `rightSum = 0` -> returns `0`.
- Pivot at index `0`, e.g. `[2, 1, -1]`: `leftSum = 0`, `rightSum = 0` -> returns `0`.
- Pivot at last index, e.g. `[1, -1, 2]`: returns `2`.
- No valid pivot, e.g. `[1, 2, 3]`: returns `-1`.
- All zeros `[0, 0, 0]`: returns leftmost index `0`.
