---
platform: leetcode
level: medium
company: visa
number: LC-1143
time_complexity: easy O(2^(M+N)) -> medium O(M x N) -> hard O(M x N)
space_complexity: easy O(M x N) -> hard O(min(M, N))
---

# Longest Common Subsequence

- Company: visa (CodeChef Visa Interview Questions / Technical Assessment, Rating 1620), platform: leetcode, number: LC-1143, level: medium
- Business analogy: In financial compliance auditing and anti-money laundering (AML) detection, investigators compare raw transaction event streams from an unverified merchant telemetry log against confirmed cardholder bank ledger records. Network jitters, merchant retry bursts, and interleaved polling pings inject noise into the streams without disturbing the underlying chronological ordering of authentic actions. Finding the Longest Common Subsequence (LCS) identifies the maximum aligned chain of genuine financial operations preserved across both systems.

## Problem

Given two strings `text1` and `text2`, return the length of their longest common subsequence. If there is no common subsequence, return `0`.

A **subsequence** of a string is a new string generated from the original string with some characters (can be none) deleted without changing the relative order of the remaining characters. (For example, `"ace"` is a subsequence of `"abcde"` while `"aec"` is not).

A **common subsequence** of two strings is a subsequence that is common to both strings.

```go
func LongestCommonSubsequence(text1 string, text2 string) int
```

### Constraints

- $1 \le \text{len(text1)}, \text{len(text2)} \le 1000$
- `text1` and `text2` consist of only lowercase English characters.

### Architecture & DP Grid Flow

```mermaid
flowchart TD
    subgraph Strings["Input Strings"]
        S1["text1: 'abcde' (Length M=5)"]
        S2["text2: 'ace'   (Length N=3)"]
    end
    subgraph DP["2D Recurrence Transition"]
        Match{"text1[i] == text2[j]?"}
        Match -->|Equal| Diag["dp[i][j] = dp[i-1][j-1] + 1"]
        Match -->|Not Equal| MaxNeighbor["dp[i][j] = max(dp[i-1][j], dp[i][j-1])"]
    end
    Strings --> DP
    DP --> Result["Final LCS Length = 3 ('ace')"]
```

### Worked Examples

- `text1 = "abcde"`, `text2 = "ace"`:
  - The longest common subsequence is `"ace"`, length = 3.
- `text1 = "abc"`, `text2 = "abc"`:
  - Identical strings, output = 3.
- `text1 = "abc"`, `text2 = "def"`:
  - No characters in common, output = 0.

## 解題口訣

> **口訣:** 二維 DP 比對 `text1[i-1]` 與 `text2[j-1]`: 字元相同就取左上角 `dp[i-1][j-1] + 1`, 不同則取上方或左方較大值; 實作可用滾動陣列將空間壓至 `O(min(M, N))`.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `LCSTableCalculator` | Rolling DP array `previousRow`, `currentRow` | Stores optimal subsequence lengths up to current prefix | $O(M \times N)$ time, $O(\min(M, N))$ space |

## Solving Direction

- Brute force checks all $2^M$ subsequences of `text1` in `text2`, leading to exponential $O(2^M \times N)$ time.
- Define `dp[i][j]` as the length of the longest common subsequence of prefixes `text1[0..i-1]` and `text2[0..j-1]`.
- Recurrence relation:
  $$\text{dp}[i][j] = \begin{cases} \text{dp}[i-1][j-1] + 1 & \text{if } \text{text1}[i-1] == \text{text2}[j-1] \\ \max(\text{dp}[i-1][j], \text{dp}[i][j-1]) & \text{if } \text{text1}[i-1] \ne \text{text2}[j-1] \end{cases}$$
- Base case: `dp[0][j] = 0` and `dp[i][0] = 0`.
- Space optimization: since each cell only depends on the previous row and the current row, rolling slices reduce memory from $O(M \times N)$ to $O(\min(M, N))$.

## Sub-problems

1. Rolling DP table solver -> `lcs_table.go` (`LCSTableCalculator`), $O(M \times N)$ time, $O(\min(M, N))$ space.
2. Entry point exposing judge API -> `longest_common_subsequence.go` (`LongestCommonSubsequence`), $O(M \times N)$.

## Composition

```mermaid
flowchart TD
    Client["Client / Judge API"] --> Entry["LongestCommonSubsequence (Entry Point)"]
    Entry --> Calculator["LCSTableCalculator.Compute"]
    Calculator --> Rolling["Row-by-Row DP Sweep"]
    Rolling --> Answer["Return Final Length"]
```

## Edge Cases

- No common characters (`"abc"`, `"def"`): returns `0`.
- Exact identical strings (`"abcdef"`, `"abcdef"`): returns full length `6`.
- Completely asymmetric lengths (single character vs 1000 characters): handles non-square dimensions smoothly.
- Repeated characters (`"aaaa"`, `"aa"`): returns `2`.
