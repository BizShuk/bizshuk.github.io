---
platform: general
level: easy
company: visa
time_complexity: easy O(N x L + U log U) -> hard O(N x L)
space_complexity: easy O(U x L) -> hard O(U x L)
---

# Second Most Frequent Word

- Company: visa (CodeChef Visa Interview Questions / Technical Assessment, Rating 1300), platform: general, level: medium
- Business analogy: In payment risk engines and merchant categorization telemetry, transactions arrive tagged with merchant descriptor tokens (e.g. `"AMZN"`, `"UBER"`, `"STRIPE"`). While the primary frequency corresponds to dominating payroll or fixed utilities, the secondary highest frequency identifies the principal discretionary spending merchant. Analyzing the second most frequent token allows the risk model to flag unusual displacement or anomalous shifts in customer purchasing behavior.

## Problem

Given a slice of strings `words`, find and return the string that has the **second highest frequency** of occurrence.

If fewer than two distinct words exist, or if all distinct words share the exact same frequency (i.e. no unique strictly smaller second maximum frequency exists), return an empty string `""`. If multiple words tie for the second highest frequency, return the lexicographically smallest word.

```go
func SecondMostFrequentWord(words []string) string
```

### Constraints

- $1 \le \text{len(words)} \le 10^5$
- $1 \le \text{len(words}[i]) \le 100$
- `words[i]` consists of lower-case English letters or alphanumeric symbols.

### Architecture & Filtering Pipeline

```mermaid
flowchart TD
    Raw["Raw Words Stream: ['aaa', 'bbb', 'ccc', 'bbb', 'aaa', 'aaa']"] --> Map["WordFrequencyMap: {'aaa': 3, 'bbb': 2, 'ccc': 1}"]
    Map --> Scan["SecondFrequencySelector: Find highest (3) and strict second highest (2)"]
    Scan --> TieBreak["Tie-break Lexicographically if needed"]
    TieBreak --> Result["Result: 'bbb'"]
```

### Worked Example

- `words = ["aaa", "bbb", "ccc", "bbb", "aaa", "aaa"]`
  - Frequency distribution: `{"aaa": 3, "bbb": 2, "ccc": 1}`.
  - Maximum frequency = 3 (`"aaa"`).
  - Second highest frequency strictly below 3 is 2 (`"bbb"`).
  - Output: `"bbb"`.

- `words = ["geeks", "for", "geeks", "for", "geeks", "aaa"]`
  - Frequency distribution: `{"geeks": 3, "for": 2, "aaa": 1}`.
  - Maximum frequency = 3.
  - Second highest frequency = 2.
  - Output: `"for"`.

## 解題口訣

> **口訣:** 用 Hash Map 統計各單字頻率後找出最高頻率 maxFreq, 再挑嚴格小於 maxFreq 的次高頻率且字典序最小單字; 不足兩類或全同頻回傳空字串.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `WordFrequencyMap` | `map[string]int` | Tracks token occurrences across arbitrary string inputs | $O(N \times L)$ build time |
| `SecondFrequencySelector` | Frequency extrema tracking | Identifies strict second maximum and resolves tie-breakers | $O(U \times L)$ scan time |

## Solving Direction

1. Build frequency map `map[string]int` by iterating through `words`.
2. If the number of unique words is less than 2, return `""`.
3. In a single scan over unique entries:
   - Identify `highestFrequency = max(freq)`.
4. In a secondary evaluation (or combined scan):
   - Identify `secondHighestFrequency = max(freq)` subject to `freq < highestFrequency`.
5. If no frequency strictly less than `highestFrequency` exists, return `""`.
6. Among all words achieving `secondHighestFrequency`, pick the lexicographically smallest candidate.
7. Total time complexity is $O(N \times L)$ where $N$ is word count and $L$ is average string length. Auxiliary space is $O(U \times L)$ where $U \le N$ is unique words count.

## Sub-problems

1. Token frequency counting -> `word_frequency_map.go` (`WordFrequencyMap`), $O(N \times L)$.
2. Second-maximum ranker with tie-breaker -> `second_frequency_selector.go` (`SecondFrequencySelector`), $O(U \times L)$.
3. Entry point wiring judge signature -> `second_most_frequent_word.go` (`SecondMostFrequentWord`), $O(N \times L)$.

## Composition

```mermaid
flowchart TD
    Client["Client / Judge API"] --> Entry["SecondMostFrequentWord (Entry Point)"]
    Entry --> Counter["WordFrequencyMap.Count"]
    Counter --> Selector["SecondFrequencySelector.SelectSecondFrequent"]
    Selector --> Result["Selected Word"]
```

## Edge Cases

- Array with fewer than 2 distinct words (`["apple"]` or `["apple", "apple"]`): returns `""`.
- All distinct words have the same frequency (`["a", "b", "c"]` all appear once): returns `""` because no second-highest rank exists.
- Tie for second place (`{"a": 2, "b": 2, "c": 3}`): returns `"a"` due to lexicographical tie-break.
- Large input size ($10^5$ items): linear hashing avoids quadratic sorting.
