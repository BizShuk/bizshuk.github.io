---
platform: hackerrank
level: medium
company: govtech
time_complexity: easy O(N x N) -> hard O(N log N)
space_complexity: easy O(1) -> hard O(N)
---

# Pairs Satisfying Math Conditions

- Business analogy: In telemetry correlation and risk-pair screening, an analytics engine counts how many unordered pairs `(i, j)` (`i < j`) satisfy either a modular divisibility rule `(a + b) % divisor == 0` or an absolute-value inequality `|a - b| + |a + b| <= limit`.

## Problem

Given an integer slice `numbers`, count the number of pairs `(i, j)` with `0 <= i < j < len(numbers)` satisfying:
1. **Modulo Divisibility Variant**: `(numbers[i] + numbers[j]) % divisor == 0`.
2. **Absolute Inequality Variant**: `|numbers[i] - numbers[j]| + |numbers[i] + numbers[j]| <= limit`.

- **Conditions**:
  - Pairs are unordered (`i < j`).
  - For negative numbers in the modulo variant, remainder is normalized to `[0, divisor - 1]`.
  - For the inequality variant, note the identity `|a - b| + |a + b| = 2 * max(|a|, |b|)`.
- **Flow**:
  - **Modulo**: Maintain a `remainderCounts` map; for each value `val`, normalize `rem = ((val % divisor) + divisor) % divisor`, add `remainderCounts[(divisor - rem) % divisor]` to the total, then increment `remainderCounts[rem]`.
  - **Inequality**: Map each element to `abs(val)`, sort ascending, and use two pointers (`left`, `right`) to count pairs where `2 * absVals[right] <= limit` (since `absVals[left] <= absVals[right]`, `max(|a|, |b|) = absVals[right]`).
- **What It Looks For**: Total `int64` count of valid pairs `(i, j)`.

### Signature

```go
func CountPairsDivisibleBy(numbers []int, divisor int) int64
func CountPairsWithinAbsSumBound(numbers []int, limit int) int64
```

### Constraints

- $0 \le \text{len}(\text{numbers}) \le 10^5$
- $-10^9 \le \text{numbers}[i] \le 10^9$
- $1 \le \text{divisor} \le 10^5$

### Worked Example

Modulo example: `numbers = [30, 20, 150, 100, 40]`, `divisor = 60`

```mermaid
flowchart LR
    N0["30 (rem 30): match 30 -> 0, map={30:1}"] --> N1["20 (rem 20): match 40 -> 0, map={30:1,20:1}"]
    N1 --> N2["150 (rem 30): match 30 -> +1, map={30:2,20:1}"]
    N2 --> N3["100 (rem 40): match 20 -> +1, map={30:2,20:1,40:1}"]
    N3 --> N4["40 (rem 40): match 20 -> +1 -> total=3"]
```

## 解題口訣

> **口訣:** 餘數加總題把負餘數正規化後用雜湊表配對互補餘數; 絕對值不等式化簡為 `2*max(|a|,|b|) <= limit`, 取絕對值排序後雙指標計數.

## Sub-problems

1. Modular complement hash counter -> `modulo_pair_counter.go` (`ModuloPairCounter`), $O(N)$ time, $O(\min(N, \text{divisor}))$ space.
2. Absolute inequality sorting + two-pointer counter -> `inequality_pair_counter.go` (`InequalityPairCounter`), $O(N \log N)$ time, $O(N)$ space.
3. Entry points exposing both variants -> `pairs_satisfying_math_conditions.go`.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `map[int]int64` | Normalized remainder -> seen count | Counts modular complements in a single pass | $O(N)$ time |
| Sorted `[]int` | Absolute magnitudes of `numbers` | Reduces `\|a-b\| + \|a+b\| <= limit` to `2 * max(\|a\|, \|b\|) <= limit` | $O(N \log N)$ time |

## Solving Direction

- Checking all $N(N-1)/2$ pairs takes $O(N^2)$ time and TLEs for $N = 10^5$.
- For modular sums, `(a + b) % D == 0` depends only on `a % D` and `b % D`, enabling $O(N)$ complement counting.
- For `|a - b| + |a + b|`, the algebraic identity `|a - b| + |a + b| = 2 * max(|a|, |b|)` turns a 2D condition into a 1D threshold on sorted magnitudes.

## Composition

```mermaid
flowchart LR
    Client["Client / Judge API"] --> ModEntry["CountPairsDivisibleBy"]
    Client --> IneqEntry["CountPairsWithinAbsSumBound"]
    ModEntry --> ModCounter["ModuloPairCounter.Count"]
    IneqEntry --> IneqCounter["InequalityPairCounter.Count"]
```

## Edge Cases

- Empty or single-element slice -> returns `0`.
- Negative numbers in modulo variant (e.g., `-2` and `2` with `divisor = 4`) -> normalized remainder handles negatives cleanly.
- `limit < 0` in inequality variant -> returns `0`.
- Large inputs ($N = 10^5$) -> `int64` return avoids 32-bit overflow.
