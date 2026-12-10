---
platform: leetcode
level: medium
company: citadel
number: LC-76
time_complexity: easy O(N^2) -> hard O(S + T)
space_complexity: O(T)
---

# Minimum Window Substring

- Business analogy: In a trade-log parser, an analyst must locate the shortest contiguous log slice that contains every required event code (with multiplicity) at least once.

## Problem

Given two strings `source` and `target`, find the shortest contiguous substring of `source` that contains every character of `target` (including duplicate counts).

- **Conditions**:
  - Characters are case-sensitive ASCII (`'A'` != `'a'`).
  - If `target` has duplicate characters (e.g., `"AAB"`), the window must contain at least that many occurrences of each character.
  - If no such substring exists, return `""`.
  - The answer is guaranteed to be unique when it exists.
- **Flow**:
  1. Count required character frequencies from `target` into `needCount` and track `requiredUnique` distinct characters.
  2. Expand `right` across `source`, incrementing `windowCount[ch]`; whenever `windowCount[ch] == needCount[ch]`, increment `formedUnique`.
  3. While `formedUnique == requiredUnique`, record the window `[left, right]` if it is shorter than `bestLen`, then shrink `left` and decrement `formedUnique` if a required character drops below `needCount`.
- **What It Looks For**: The minimum-length substring `source[bestStart : bestStart+bestLen]`, or `""` if no valid window exists.

### Signature

```go
func MinWindow(source, target string) string
```

### Constraints

- $1 \le \text{len}(\text{source}), \text{len}(\text{target}) \le 10^5$
- `source` and `target` consist of uppercase and lowercase English letters.

### Worked Example

Input: `source = "ADOBECODEBANC"`, `target = "ABC"`

```mermaid
flowchart LR
    W1["[0..5] 'ADOBEC' (valid, len 6)"] --> W2["Expand to 'ADOBECODEBA', shrink left -> [5..10] 'CODEBA' (len 6)"]
    W2 --> W3["Expand to end, shrink left -> [9..12] 'BANC' (valid, len 4 -> BEST)"]
```

- Output: `"BANC"`.

### 口訣與 Go 參考實作

> **口訣：** 右擴湊齊目標字元數與種類數（`have == need`），達標後就持續左縮更新最短區間，直到缺字元為止。

```go
func MinWindow(source, target string) string {
	if len(target) == 0 || len(source) < len(target) {
		return ""
	}

	var needCount, windowCount [128]int
	requiredUnique := 0
	for i := 0; i < len(target); i++ {
		ch := target[i]
		if needCount[ch] == 0 {
			requiredUnique++
		}
		needCount[ch]++
	}

	formedUnique, left := 0, 0
	bestStart, bestLen := 0, len(source)+1

	for right := 0; right < len(source); right++ {
		ch := source[right]
		windowCount[ch]++
		if needCount[ch] > 0 && windowCount[ch] == needCount[ch] {
			formedUnique++ // 剛好達標才加 1
		}

		for formedUnique == requiredUnique {
			if right-left+1 < bestLen {
				bestLen = right - left + 1
				bestStart = left
			}

			out := source[left]
			windowCount[out]--
			if needCount[out] > 0 && windowCount[out] < needCount[out] {
				formedUnique-- // 跌破目標才減 1
			}
			left++
		}
	}

	if bestLen > len(source) {
		return ""
	}
	return source[bestStart : bestStart+bestLen]
}
```

## Sub-problems

1. Two-Pointer Sliding Window Frequency Matcher -> `minimum_window_substring.go` (`MinWindow`), $O(S + T)$ time, $O(1)$ ASCII array space.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `needCount` | `[128]int` char frequencies | O(1) ASCII frequency lookup | $O(1)$ space |
| `windowCount` | `[128]int` current window | tracks matched characters dynamically | $O(1)$ space |

## Solving Direction

- Fixed `[128]int` arrays avoid hash-map overhead on ASCII keys.
- Tracking `formedUnique` lets us test window validity in $O(1)$ instead of scanning all 128 buckets on every step.

## Composition

```mermaid
flowchart LR
    Client["main.go"] --> Entry["MinWindow"]
    Entry --> Need["needCount [128]int"]
    Entry --> Win["windowCount [128]int"]
```

## Edge Cases

- `len(source) < len(target)` or `len(target) == 0`: return `""`.
- No valid window exists: return `""`.
