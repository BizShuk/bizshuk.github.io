---
platform: general
level: medium
number: LC-49
time_complexity: easy O(N x N x M) -> hard O(N x M)
space_complexity: easy O(1) -> hard O(N x M)
---

# Group Anagrams

general (from an interview question bank), medium, Data Structures & Algorithms. Same question as LeetCode 49. Business analogy: bucket incoming product SKUs by their bill of materials, so two SKUs built from the same parts in a different order land in the same bin.

## Problem

Given an array of strings, group together the words that are anagrams of each other (e.g. `gas`, `sag`). The order of the groups and of the words inside a group does not matter.

```go
func GroupAnagrams(strs []string) [][]string
```

Constraints (assumed, typical for this question): `len(strs)` up to `10⁴`, each word up to `100` characters. Words may be empty or repeated. `GroupAnagrams` accepts any Unicode; `GroupAnagramsLower` assumes `a`-`z` only.

Example: `["eat", "tea", "tan", "ate", "nat", "bat"]` gives `[["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]` in any order.

## 解題口訣

> **口訣:** 幫每個單字算正規化簽章 (字元排序或 26 字母計數), 異位詞必得同一把 Key, 進雜湊表同桶歸位.

## Data Structures

| Structure                  | Stores                                                                                        | Why it fits                                                                  | Cost                                                        |
| -------------------------- | --------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- | ----------------------------------------------------------- |
| canonical key (`string`)   | a signature equal for all anagrams and different otherwise: sorted runes, or 26 letter counts | turns "are these two anagrams?" into plain equality                          | sorted: `O(m log m)`; counts: `O(m)` per word of length `m` |
| `map[string]int` key index | signature -> position of its group in the output                                              | one hash lookup finds the bucket; the index keeps groups in first-seen order | `O(1)` average per word                                     |
| `[][]string` groups        | the buckets themselves                                                                        | the answer shape, filled in one pass                                         | `O(total chars)` space                                      |

## Solving Direction

- Anagram-ness is an equivalence relation; pick a canonical representative (signature) per class and bucket by it.
- One pass: compute the signature, look it up, append the word to that bucket.
- Naive pairwise comparison is `O(n² · m)` = `10¹⁰` for `n = 10⁴`, `m = 100`; hashing signatures makes it `O(n · m log m)` or `O(n · m)`.
- Sorting runes is alphabet-agnostic; counting is linear but only for a fixed small alphabet. Both are the same step, so the signature is a swappable policy.

## Sub-problems

1. Canonical signature by sorting the word's runes -> `sorted_key.go` (`SortedKey.Key`), `O(m log m)`.
2. Canonical signature by counting `a`-`z` -> `count_key.go` (`CountKey.Key`), `O(m)`.
3. Bucket words by signature, preserving first-seen group order -> `grouper.go` (`Grouper.Add`, `Grouper.Groups`, `Keyer` interface), `O(1)` average per word plus the key cost.
4. Wire a keyer into a grouper and feed the input -> `group_anagrams.go` (`GroupAnagrams`, `GroupAnagramsLower`), `O(n · key cost)` total.

## Composition

`GroupAnagrams` builds a `Grouper` with a `SortedKey`, adds each word, returns `Groups()`. `GroupAnagramsLower` is the same wiring with a `CountKey`. The `Keyer` interface is the Strategy seam: a case-insensitive or whitespace-ignoring variant ("group phrases that are anagrams") swaps only the keyer; a variant asking only for the number of groups reads `len(Groups())` or the grouper's index size.

## Edge Cases

- empty input -> empty result, not `nil` groups
- empty strings group together
- duplicate words stay in the same group, both kept
- single-letter words, words with no anagram partner
- same letters, different multiplicities (`aab` vs `abb`) must not group
- Unicode runes (`GroupAnagrams` only), e.g. `日本` and `本日`
- large input: `10⁴` words of length `100` would take `10¹⁰` steps pairwise
