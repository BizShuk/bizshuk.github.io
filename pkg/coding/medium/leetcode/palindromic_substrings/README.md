---
platform: leetcode
level: medium
number: LC-647
time_complexity: easy O(N x N x N) -> hard O(N x N)
space_complexity: easy O(N x N) -> hard O(1)
---

# Palindromic Substrings

- Platform: LeetCode 647 ([link](https://leetcode.com/problems/palindromic-substrings/))
- Level: medium
- Business analogy: counting every mirrored stretch in a DNA strand; each mirror grows outward from one center, so you walk centers, not all substrings.

## Problem

Given a string `s`, return how many of its substrings are palindromes. Substrings at different positions count separately even if their text is equal.

```go
func CountSubstrings(inputStr string) int
```

- `1 <= len(s) <= 1000`
- `s` is lowercase English letters.

Worked example `"aaa"`: `"a"` x3, `"aa"` x2, `"aaa"` x1, total `6`. `"abc"` gives `3` (only the single letters).

## 解題口訣

> **口訣:** 枚舉 `2n - 1` 個奇數點與偶數縫中心, 雙指標往兩側外擴比對; 左右相等就累加並繼續, 一遇不同即換下個中心.

## Data Structures

| Structure                             | Stores                                                                    | Why it fits                                                                                                   | Cost                                      |
| ------------------------------------- | ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| `Expander` (the string + two indices) | a window `[lo, hi]` grown one step each side                              | a palindrome stays a palindrome only while the two new ends match, so each center stops at its first mismatch | `O(k)` for `k` palindromes on that center |
| `CenterSweep` (the string)            | the `2n-1` centers: `n` letters (odd length) and `n-1` gaps (even length) | every palindrome has exactly one center, so each is counted once                                              | `O(n^2)` worst case, `O(1)` space         |

## Solving Direction

- Invariant: if `s[lo..hi]` is a palindrome, `s[lo-1..hi+1]` is one exactly when `s[lo-1] == s[hi+1]`.
- So grow outward from each center and count every successful step; the first mismatch ends that center.
- Naive: list all `O(n^2)` substrings and check each in `O(n)`, `O(n^3)`. Expanding reuses the inner check, `O(n^2)` worst case (all same letter) and near `O(n)` on random text.
- The `O(n^2)` DP table gives the same time with `O(n^2)` memory, so center expansion is the better fit. Manacher is `O(n)`, but `n <= 1000` does not need it.

## Sub-problems

1. Count the palindromes that share one center -> [expander.go](expander.go) `Expander.Count(lo, hi)`, `O(k)`.
2. List all `2n-1` odd and even centers and add up their counts -> [center_sweep.go](center_sweep.go) `CenterSweep.Total()`, `O(n^2)` worst case.
3. Expose the judge API -> [center_sweep.go](center_sweep.go) `CountSubstrings`.

## Composition

`CountSubstrings` builds a `CenterSweep` over `s` and returns `Total()`. The sweep owns one `Expander` and calls `Count(i, i)` (odd) and `Count(i, i+1)` (even) for every index.

Variants:

- Longest Palindromic Substring (LeetCode 5): keep `Expander`, and have it return the widest window instead of the count; change the sweep to keep the widest window instead of summing.
- `O(n)` requirement: replace `CenterSweep` + `Expander` with a Manacher radius array; the entry point stays the same.

## Edge Cases

- Platform examples: `"abc" -> 3`, `"aaa" -> 6`
- Single letter: `1`
- Two equal letters `"aa" -> 3`; two different `"ab" -> 2`
- Even-only palindrome `"abba" -> 6`; odd-only `"aba" -> 4`
- Palindromes that overlap `"abaab" -> 8`
- Large input: `n = 1000` of one letter gives `n(n+1)/2 = 500500`, the worst case for expansion. The random cross-check compares against the `O(n^3)` naive count.
