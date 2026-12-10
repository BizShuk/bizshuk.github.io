---
platform: leetcode
level: medium
company: jumptrading
number: LC-60
time_complexity: easy O(N! * N) -> hard O(N^2)
space_complexity: O(N)
---

# Permutation Sequence

- Business analogy: Index directly into the `kthOrder`-th lexicographical state of `totalDigits` ordered events using the factorial number system, avoiding brute-force enumeration.

## Problem

Given `totalDigits` and `kthOrder`, return the `kthOrder`-th (1-indexed) permutation in lexicographical order of the digits `1` through `totalDigits`.

- **Conditions**:
  - Digits `1..totalDigits` are each used exactly once.
  - Permutations are ordered lexicographically from `1` to `totalDigits!`.
- **Flow**:
  1. Precompute factorials `0!..totalDigits!` and populate `candidates = [1, 2, ..., totalDigits]`.
  2. Convert `kthOrder` to 0-based `remaining = kthOrder - 1`.
  3. For each position from `totalDigits` down to `1`, compute `pickIdx = remaining / (pos-1)!`, append `candidates[pickIdx]` to output, remove it from `candidates`, and set `remaining %= (pos-1)!`.
- **What It Looks For**: A string of `totalDigits` characters representing the exact `kthOrder`-th permutation.

### Signature

```go
func GetPermutation(totalDigits, kthOrder int) string
```

### Constraints

- $1 \le \text{totalDigits} \le 9$
- $1 \le \text{kthOrder} \le \text{totalDigits}!$

### Worked Example

Input: `totalDigits = 4`, `kthOrder = 9` (`remaining = 8`)

```mermaid
flowchart LR
    P4["pos 4: 8 / 3! = 1 -> pick '2' from [1,2,3,4], rem=2"] --> P3["pos 3: 2 / 2! = 1 -> pick '3' from [1,3,4], rem=0"]
    P3 --> P2["pos 2: 0 / 1! = 0 -> pick '1' from [1,4], rem=0"]
    P2 --> P1["pos 1: pick '4' -> Result '2314'"]
```

- Output: `"2314"`.

## 解題口訣

> **口訣:** 先把 `k` 減一轉零基, 每一位用剩餘數除以 `(pos-1)!` 商當選字索引, 餘數留給下一位繼續切塊.

## Sub-problems

1. Factorial Number System Digit Selector -> `permutation_sequence.go` (`GetPermutation`), $O(N^2)$ time, $O(N)$ space.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `factorial` | `[]int` precomputed `i!` | determines block size for each digit position | $O(N)$ space |
| `candidates` | `[]int` remaining digits | ordered pool from which digit `remaining / (pos-1)!` is picked | $O(N)$ space |

## Solving Direction

- Each choice of the leading digit partitions the remaining `(pos-1)!` permutations into equal-sized lexicographical blocks, enabling direct division indexing.

## Composition

```mermaid
flowchart LR
    Client["main.go"] --> Entry["GetPermutation"]
    Entry --> Fact["factorial []int"]
    Entry --> Pool["candidates []int"]
```

## Edge Cases

- `totalDigits == 1`: returns `"1"`.
- `kthOrder == totalDigits!`: returns reverse-sorted digits.
