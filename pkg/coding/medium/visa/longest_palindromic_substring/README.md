---
platform: leetcode
level: medium
company: visa
number: LC-5
time_complexity: easy O(N^3) -> medium O(N^2) -> hard O(N)
space_complexity: easy O(N^2) -> hard O(1)
---

# Longest Palindromic Substring

- Company: visa (CodeChef Visa Interview Questions / Technical Assessment, Rating 1620), platform: leetcode, number: LC-5, level: medium
- Business analogy: In financial cryptography and hardware security module (HSM) token validation, authorization cryptograms and verification digests undergo parity and reflection checks. Symmetric palindromic segments in raw masked strings can indicate cryptographic echo traps or dual-channel data mirroring. Identifying the longest palindromic substring isolates the largest symmetric payload window for cryptographic validation and tokenization unmasking.

## Problem

Given a string `sourceText`, return the longest palindromic substring in `sourceText`.

A string is **palindromic** if it reads the same forward and backward.

```go
func LongestPalindrome(sourceText string) string
```

### Constraints

- $1 \le \text{len(sourceText)} \le 1000$
- `sourceText` consists of only digits and English letters.

### Architecture & Center Expansion Diagram

```mermaid
flowchart TD
    subgraph Centers["2N - 1 Expansion Centers"]
        Odd["Odd Centers (radius around character i) e.g. 'b-a-b'"]
        Even["Even Centers (radius between characters i and i+1) e.g. 'c-b-b-c'"]
    end
    subgraph Expand["Bidirectional Expansion"]
        Walk["left--, right++ while sourceText[left] == sourceText[right]"]
        Track["Track startIndex and maxPalindromeLength"]
    end
    Centers --> Expand
    Expand --> Slice["Extract sourceText[startIndex : startIndex + maxPalindromeLength]"]
```

### Worked Examples

- `sourceText = "babad"`:
  - `"bab"` or `"aba"` are both valid palindromes of length 3.
  - Output: `"bab"` (or `"aba"`).

- `sourceText = "cbbd"`:
  - `"bb"` is the longest palindromic substring of length 2.
  - Output: `"bb"`.

## 解題口訣

> **口訣:** 列舉全部 `2N - 1` 個中心點 (單字元奇數中心與雙字元偶數中心), 各自向左右雙指針擴展直到字元不等或越界, 全程更新最長回文的起點與長度.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `PalindromeExpander` | Optimal substring indices `(startIndex, maxPalindromeLength)` | Expands outward from $2N - 1$ centers with zero heap allocations | $O(N^2)$ time, $O(1)$ space |
| `ManacherSolver` | Transformed string bytes, Palindrome radius array `radius[]` | Utilizes symmetry/mirror property around center to skip redundant comparisons | $O(N)$ time, $O(N)$ space |

## Solving Direction

- A naive brute force tests all $O(N^2)$ substrings for the palindrome property in $O(N)$ time each, leading to $O(N^3)$ time.
- A 2D Dynamic Programming table tabulates `isPalindrome[i][j]` in $O(N^2)$ time but consumes $O(N^2)$ auxiliary memory.
- Optimal Center Expansion (`PalindromeExpander`): observe that a palindrome mirrors around its center.
  - There are $N$ single-character centers (odd length palindromes).
  - There are $N - 1$ between-character centers (even length palindromes).
  - Total $2N - 1$ candidate centers.
  - For each center, expand outward while characters match (`sourceText[leftCursor] == sourceText[rightCursor]`).
  - Runs in $O(N^2)$ time and $O(1)$ extra space.
- Linear Manacher's Algorithm (`ManacherSolver`):
  - Inserts boundary sentinels (`^`, `$`) and `#` between characters to unify odd and even palindromes into odd-length ones in a transformed string of length $2N + 3$.
  - Maintains the rightmost palindrome center $C$ and right boundary $R$.
  - For current index $i$, mirrors to $i' = 2C - i$. If $i < R$, initializes `radius[i] = min(R - i, radius[i'])`.
  - Extends palindrome beyond $R$ only when needed, guaranteeing each character is matched at most once during expansion advances.
  - Runs in $O(N)$ time and $O(N)$ space.

## Sub-problems

1. Two-pointer center expansion solver -> `palindrome_expander.go` (`PalindromeExpander`), $O(N^2)$ time, $O(1)$ space.
2. Manacher linear-time solver -> `manacher_solver.go` (`ManacherSolver`), $O(N)$ time, $O(N)$ space.
3. Entry point exposing judge API -> `longest_palindromic_substring.go` (`LongestPalindrome`).

## Composition

```mermaid
flowchart TD
    Client["Client / Judge API"] --> Entry["LongestPalindrome (Entry Point)"]
    Entry --> Expander["PalindromeExpander.FindLongest"]
    Expander --> OddSweep["Expand from i, i"]
    Expander --> EvenSweep["Expand from i, i+1"]
    OddSweep --> BestCheck["Update Global Longest"]
    EvenSweep --> BestCheck
    BestCheck --> SliceOutput["Return Substring Slice"]
```

## Edge Cases

- Single character string (`"a"`): returns `"a"`.
- All characters identical (`"aaaa"`): returns `"aaaa"`.
- No palindrome greater than length 1 (`"abcd"`): returns `"a"`.
- Even length palindrome (`"cbbd"`): returns `"bb"`.
- Palindrome at the very end (`"abacdfgdcaba"`): handles boundaries without slice out-of-bounds panics.
