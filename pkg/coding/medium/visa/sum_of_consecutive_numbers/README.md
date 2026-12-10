---
platform: leetcode
level: medium
company: visa
number: LC-829
time_complexity: easy O(N) -> hard O(sqrt(N))
space_complexity: easy O(1) -> hard O(1)
---

# Sum of Consecutive Numbers

- Company: visa (CodeChef Visa Interview Questions / Technical Assessment, Rating 1510), platform: leetcode, number: LC-829, level: hard
- Business analogy: In recurring installment reconciliation and revolving credit debt management, customers restructure an outstanding balance `targetSum` into schedules of equal periodic increments ($a, a+1, a+2, \dots, a+k-1$). Each schedule represents a valid ladder of consecutive micro-repayments. The billing arbitration engine must calculate the total number of distinct consecutive installment schedules that sum exactly to `targetSum` in sub-millisecond time without iterating through billions of simulated payment combinations.

## Problem

Given an integer `targetSum`, return the number of ways you can write `targetSum` as the sum of **consecutive positive integers**.

(Note: sequences of length 1, e.g. `targetSum = targetSum`, are valid by definition).

```go
func ConsecutiveNumbersSum(targetSum int) int
```

### Constraints

- $1 \le \text{targetSum} \le 10^9$

### Architecture & Arithmetic Progression Factorization

```mermaid
flowchart TD
    Formula["Target Equation: targetSum = k * a + k(k - 1) / 2"] --> Rearrange["k * a = targetSum - k(k - 1) / 2"]
    Rearrange --> Condition["Valid positive integer a >= 1 requires:"]
    Condition --> Bound["1. k(k - 1) / 2 < targetSum (k <= sqrt(2 * targetSum))"]
    Condition --> Divisible["2. (targetSum - k(k - 1) / 2) % k == 0"]
    Bound --> Loop["Loop k from 1 to sqrt(2 * targetSum)"]
    Divisible --> Count["Increment validScheduleCount when divisible"]
    Loop --> Count
    Count --> Result["Total Valid Ways Count"]
```

### Worked Examples

- `targetSum = 5`:
  - $k = 1$: $a = (5 - 0) / 1 = 5$ (sequence: `[5]`).
  - $k = 2$: $a = (5 - 1) / 2 = 2$ (sequence: `[2, 3]`).
  - $k = 3$: $3(2)/2 = 3 < 5$, $a = (5 - 3) / 3 = 2/3$ (not integer).
  - Output: `2`.

- `targetSum = 9`:
  - $k = 1$: $a = 9$ (`[9]`).
  - $k = 2$: $a = (9 - 1) / 2 = 4$ (`[4, 5]`).
  - $k = 3$: $a = (9 - 3) / 3 = 2$ (`[2, 3, 4]`).
  - Output: `3`.

- `targetSum = 15`:
  - $15 = 15$ ($k=1$)
  - $15 = 7 + 8$ ($k=2$)
  - $15 = 4 + 5 + 6$ ($k=3$)
  - $15 = 1 + 2 + 3 + 4 + 5$ ($k=5$)
  - Output: `4`.

## 解題口訣

> **口訣:** 列舉連續正整數序列長度 `k` (滿足 `k*(k-1)/2 < targetSum`, 即 `k` 不超過 `sqrt(2N)`), 只要剩餘差值 `targetSum - k*(k-1)/2` 能被 `k` 整除就對應一組正整數起點 `a`.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `ConsecutiveSequenceFactorizer` | Arithmetic progression parameters `k, a` | Evaluates algebraic constraints using 64-bit integer arithmetic | $O(\sqrt{N})$ time, $O(1)$ space |

## Solving Direction

- A naive two-pointer or sliding-window approach iterates up to $N = 10^9$, requiring $O(N)$ operations and resulting in Time Limit Exceeded (TLE).
- Let $k$ be the length of consecutive positive integers starting at $a \ge 1$:
  $$a, a+1, a+2, \dots, a+k-1$$
- The arithmetic sum of these $k$ terms is:
  $$\text{targetSum} = \sum_{i=0}^{k-1} (a + i) = k \cdot a + \frac{k(k-1)}{2}$$
- Rearranging for the starting integer $a$:
  $$a = \frac{\text{targetSum} - \frac{k(k-1)}{2}}{k}$$
- For $a$ to be a valid positive integer ($a \ge 1$):
  1. The triangular offset $\frac{k(k-1)}{2}$ must be strictly less than $\text{targetSum}$. This bounds $k < \sqrt{2 \times \text{targetSum}}$. For $\text{targetSum} = 10^9$, $k \le \sqrt{2 \times 10^9} \approx 44,721$ iterations.
  2. The numerator $\text{targetSum} - \frac{k(k-1)}{2}$ must be divisible by $k$ without remainder (`numerator % k == 0`).
- By testing every integer $k \ge 1$ up to the square root bound, we find all valid representations in $O(\sqrt{N})$ time with $O(1)$ auxiliary space.

## Sub-problems

1. Arithmetic progression factorizer -> `consecutive_sequence_factorizer.go` (`ConsecutiveSequenceFactorizer`), $O(\sqrt{N})$ time, $O(1)$ space.
2. Entry point exposing judge API -> `sum_of_consecutive_numbers.go` (`ConsecutiveNumbersSum`), $O(\sqrt{N})$.

## Composition

```mermaid
flowchart TD
    Client["Client / Judge API"] --> Entry["ConsecutiveNumbersSum (Entry Point)"]
    Entry --> Factorizer["ConsecutiveSequenceFactorizer.CountWays"]
    Factorizer --> Loop["Iterate sequenceLength k starting from 1"]
    Loop --> BoundCheck{"k*(k-1)/2 < targetSum?"}
    BoundCheck -->|No| Terminate["Return accumulated count"]
    BoundCheck -->|Yes| DivCheck{"(targetSum - k*(k-1)/2) % k == 0?"}
    DivCheck -->|Yes| Inc["count++"]
    DivCheck -->|No| Advance["k++"]
    Inc --> Advance
    Advance --> BoundCheck
```

## Edge Cases

- `targetSum = 1`: sequence `[1]`, output = `1`.
- Prime numbers (`targetSum = 5`): $5$ and $2+3$, output = `2`.
- Powers of two (`targetSum = 16`): only $16$ itself (no odd divisors $> 1$), output = `1`.
- Maximum constraint `targetSum = 10^9`: $k$ reaches $\approx 44,721$ iterations, finishing in under $1\text{ms}$ with 64-bit integer calculations preventing intermediate overflow.
