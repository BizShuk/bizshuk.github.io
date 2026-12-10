---
platform: leetcode
level: medium
company: google
number: LC-875
time_complexity: easy O(N * M) -> hard O(N log M)
space_complexity: O(1)
---

# Koko Eating Bananas

- Business analogy: Given batch queues of varying sizes and a hard SLA deadline, find the minimum steady processing throughput per hour needed to clear all queues on time.

## Problem

Given `bananaPiles` where `bananaPiles[i]` is the number of bananas in the `i`-th pile, and `guardHours` representing the total hours before the guards return, determine the minimum integer eating speed `eatingSpeed` (bananas per hour) such that all piles can be finished within `guardHours`.

- **Conditions**:
  - In each hour, Koko chooses a single pile and eats up to `eatingSpeed` bananas from it.
  - If a pile has fewer than `eatingSpeed` bananas, she finishes it and waits until the next hour starts.
  - `guardHours >= len(bananaPiles)` is guaranteed, so a valid speed always exists (at most `max(bananaPiles)`).
- **Flow**:
  1. Set the search bounds `lowSpeed = 1` and `highSpeed = max(bananaPiles)`.
  2. While `lowSpeed < highSpeed`, test `candidateSpeed = lowSpeed + (highSpeed - lowSpeed) / 2`.
  3. Compute `totalHours = sum((pile + candidateSpeed - 1) / candidateSpeed)` across all piles.
  4. If `totalHours <= guardHours`, shrink `highSpeed = candidateSpeed`; otherwise set `lowSpeed = candidateSpeed + 1`.
- **What It Looks For**: The minimum integer `eatingSpeed` that finishes all piles within `guardHours`.

### Signature

```go
func MinEatingSpeed(bananaPiles []int, guardHours int) int
```

### Constraints

- $1 \le \text{len}(\text{bananaPiles}) \le 10^4$
- $\text{len}(\text{bananaPiles}) \le \text{guardHours} \le 10^9$
- $1 \le \text{bananaPiles}[i] \le 10^9$

### Worked Example

Input: `bananaPiles = [3, 6, 7, 11]`, `guardHours = 8`

```mermaid
flowchart LR
    B1["low=1, high=11 -> mid=6 (6 hrs <= 8) -> high=6"] --> B2["low=1, high=6 -> mid=3 (10 hrs > 8) -> low=4"]
    B2 --> B3["low=4, high=6 -> mid=5 (8 hrs <= 8) -> high=5"]
    B3 --> B4["low=4, high=5 -> mid=4 (8 hrs <= 8) -> return 4"]
```

- Output: `4`.

### Go 參考實作

```go
func MinEatingSpeed(bananaPiles []int, guardHours int) int {
	lowSpeed, highSpeed := 1, 0
	for _, pile := range bananaPiles {
		if pile > highSpeed {
			highSpeed = pile
		}
	}

	for lowSpeed < highSpeed {
		candidateSpeed := lowSpeed + (highSpeed-lowSpeed)/2
		totalHours := 0
		for _, pile := range bananaPiles {
			totalHours += (pile + candidateSpeed - 1) / candidateSpeed // 無條件進位
		}
		if totalHours <= guardHours {
			highSpeed = candidateSpeed // 速度夠快，保留並往左找更小值
		} else {
			lowSpeed = candidateSpeed + 1 // 太慢了，必須加速
		}
	}
	return lowSpeed
}
```

## 解題口訣

> **口訣:** 二分猜速度, 不算原陣列算答案; 夠快就往左縮保底, 太慢就往右加一.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `lowSpeed`, `highSpeed` | integer search bounds `[1, max(bananaPiles)]` | total hours is monotonically non-increasing with speed | $O(1)$ space |

## Solving Direction

- Instead of searching inside `bananaPiles`, binary-search the monotonic answer space `[1, max(bananaPiles)]`.
- Naive linear search tests `k = 1, 2, ...` up to $10^9$ (`O(N * M)` TLE); binary search halves the speed range in $\le 30$ steps (`O(N log M)`).

## Sub-problems

1. Binary Search on Answer & Feasibility Scan -> `eating_speed_solver.go` (`EatingSpeedSolver.MinEatingSpeed`), $O(N \log M)$ time, $O(1)$ space.

## Composition

```mermaid
flowchart LR
    Client["main.go"] --> Entry["MinEatingSpeed"]
    Entry --> Solver["EatingSpeedSolver"]
    Solver --> Check["hoursNeeded(candidateSpeed) <= guardHours"]
```

## Edge Cases

- `guardHours == len(bananaPiles)`: must finish every pile in 1 hour, so answer equals `max(bananaPiles)`.
- Single pile `[1000000000]` with `guardHours = 2`: returns `500000000`.
