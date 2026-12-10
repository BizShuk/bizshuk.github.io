---
platform: hackerrank
level: easy
company: govtech
number: LC-1768
time_complexity: easy O(N + M) -> hard O(N + M)
space_complexity: easy O(N + M) -> hard O(N + M)
---

# Merge Strings Alternately

- Business analogy: In a token-generation service, two independent character streams (primary seed and secondary salt) are interleaved character-by-character to produce a composite passphrase, appending any trailing characters from the longer stream at the end.

## Problem

Given two strings `primarySeed` and `secondarySalt`, merge them by adding characters in alternating order starting with `primarySeed`.

- **Conditions**:
  - Take one byte from `primarySeed`, then one byte from `secondarySalt`, repeating until one string is exhausted.
  - Append the remaining tail of the longer string directly to the end.
- **Flow**:
  1. Pre-allocate a `strings.Builder` with capacity `len(primarySeed) + len(secondarySalt)`.
  2. Walk both strings simultaneously up to `min(len(primarySeed), len(secondarySalt))`.
  3. Append any leftover suffix from whichever string is longer.
- **What It Looks For**: The interleaved merged string.

### Signature

```go
func MergeStringsAlternately(primarySeed string, secondarySalt string) string
```

### Constraints

- $0 \le \text{len}(\text{primarySeed}), \text{len}(\text{secondarySalt}) \le 10^4$
- Strings consist of lowercase English letters.

### Worked Example

Input: `primarySeed = "abc"`, `secondarySalt = "pqrst"`

```mermaid
flowchart LR
    Step1["idx 0: a + p -> ap"] --> Step2["idx 1: b + q -> apbq"]
    Step2 --> Step3["idx 2: c + r -> apbqcr"]
    Step3 --> Tail["Remaining tail 'st' -> apbqcrst"]
```

- Output: `"apbqcrst"`.

## 解題口訣

> **口訣:** 雙指標同步交錯取字元寫入預先配置容量的 strings.Builder, 其中一條走完後直接把較長字串的剩餘尾段接在後面.

## Sub-problems

1. Alternating two-pointer string interleaver -> `alternating_merger.go` (`AlternatingMerger`), $O(N + M)$ time, $O(N + M)$ space.
2. Entry point exposing judge API -> `merge_strings_alternately.go` (`MergeStringsAlternately`), $O(N + M)$ time.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `strings.Builder` | Pre-sized byte buffer | Avoids $O((N+M)^2)$ quadratic string concatenation reallocations | $O(N + M)$ time & space |

## Solving Direction

- Naive string concatenation (`result += ...`) in a loop reallocates on every step.
- Pre-growing `strings.Builder` to `len(primarySeed) + len(secondarySalt)` performs a single allocation and appends each byte in $O(1)$ amortized time.

## Composition

```mermaid
flowchart LR
    Client["Client / Judge API"] --> Entry["MergeStringsAlternately"]
    Entry --> Merger["AlternatingMerger.Merge"]
    Merger --> Output["Interleaved Passphrase"]
```

## Edge Cases

- Equal lengths (`"abc"`, `"xyz"`) -> `"axbycz"`.
- First string longer (`"abcd"`, `"pq"`) -> `"apbqcd"`.
- Second string longer (`"ab"`, `"pqrs"`) -> `"apbqrs"`.
- One or both strings empty -> returns the non-empty string or `""`.
