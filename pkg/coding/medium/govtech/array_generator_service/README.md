---
platform: hackerrank
level: medium
company: govtech
number: LC-829
time_complexity: easy O(S) -> hard O(sqrt(S))
space_complexity: easy O(1) -> hard O(1)
---

# Array Generator Service

- Business analogy: A sequence generator service accepts a positive starting integer `startVal` and a positive `targetSum`, producing a consecutive integer array `[startVal, startVal+1, ..., startVal+termCount-1]` whose sum equals `targetSum`. Given `targetSum`, the capacity planner must count how many valid positive integers `startVal` can seed such an array.

## Problem

Given a positive integer `targetSum`, count how many distinct positive integers `startVal >= 1` can form a contiguous arithmetic sequence of length `termCount >= 1` with common difference `1` whose sum equals `targetSum`.

- **Conditions**:
  - `startVal` must be a **positive integer** (`startVal >= 1`).
  - `termCount` must be a **positive integer** (`termCount >= 1`), so the length-1 array `[targetSum]` is always valid.
  - $\frac{\text{termCount}(2 \cdot \text{startVal} + \text{termCount} - 1)}{2} = \text{targetSum} \implies \text{termCount}(2 \cdot \text{startVal} + \text{termCount} - 1) = 2 \cdot \text{targetSum}$.
- **Flow**:
  1. Compute `doubleTarget = 2 * targetSum`.
  2. Enumerate `termCount` from `1` while `termCount * termCount < doubleTarget` (since `2*startVal + termCount - 1 > termCount` for `startVal >= 1`).
  3. Check if `doubleTarget % termCount == 0`.
  4. Let `quotient = doubleTarget / termCount`; compute `numerator = quotient - termCount + 1`.
  5. If `numerator > 0 && numerator % 2 == 0`, then `startVal = numerator / 2` is a valid positive integer; increment `validCount`.
- **What It Looks For**: Total count of valid positive starting values `startVal`.

### Signature

```go
func CountValidStartValues(targetSum int64) int
```

### Constraints

- $1 \le \text{targetSum} \le 10^{12}$

### Worked Example

Input: `targetSum = 10` (`doubleTarget = 20`)

```mermaid
flowchart LR
    M1["termCount=1: 20/1=20, num=20-1+1=20 (even) -> k=10 ([10])"] --> M2["termCount=2: 20/2=10, num=10-2+1=9 (odd) -> invalid"]
    M2 --> M3["termCount=3: 20%3!=0 -> invalid"]
    M3 --> M4["termCount=4: 20/4=5, num=5-4+1=2 (even) -> k=1 ([1,2,3,4]) -> Total 2"]
```

- Output: `2` (`startVal = 1` and `startVal = 10`).

## 解題口訣

> **口訣:** 等差數列和化簡為 `m(2k + m - 1) = 2S`, 枚舉長度 `m < sqrt(2S)` 整除 `2S` 且 `(2S/m - m + 1)` 為正偶數即得一組正整數起點.

## Sub-problems

1. Arithmetic progression divisor factorization -> `sequence_factorizer.go` (`SequenceFactorizer`), $O(\sqrt{S})$ time, $O(1)$ space.
2. Entry point exposing judge API -> `array_generator_service.go` (`CountValidStartValues`), $O(\sqrt{S})$ time.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `SequenceFactorizer` | Scalar `int64` loop counter `termCount` | Enumerates only divisors up to $\sqrt{2S}$ with zero heap allocation | $O(\sqrt{S})$ time, $O(1)$ space |

## Solving Direction

- Sliding-window or brute-force enumeration of `startVal` takes $O(S)$ time and TLEs when $S = 10^{12}$.
- Rearranging the arithmetic progression sum into $m(2k + m - 1) = 2S$ shows that $m^2 < 2S$ whenever $k \ge 1$.
- Testing each $m$ up to $\sqrt{2S}$ checks every possible sequence length in $O(\sqrt{S})$ time and $O(1)$ space.

## Composition

```mermaid
flowchart LR
    Client["Client / Judge API"] --> Entry["CountValidStartValues"]
    Entry --> Factorizer["SequenceFactorizer.CountValidStarts"]
    Factorizer --> Output["Valid Start Count"]
```

## Edge Cases

- `targetSum <= 0` -> returns `0`.
- `targetSum = 1` -> returns `1` (`[1]`).
- Power of 2 (e.g. `targetSum = 8`) -> returns `1` (only `[8]`, since odd divisors > 1 do not exist).
- Large `targetSum` ($10^9$ or $10^{12}$) -> `int64` avoids multiplication overflow in `2 * targetSum` and `termCount * termCount`.
