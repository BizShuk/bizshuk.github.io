---
platform: hackerrank
level: easy
company: govtech
number: LC-350
time_complexity: easy O(N x M) -> hard O(N + M + K log K)
space_complexity: easy O(min(N, M)) -> hard O(N)
---

# Volcanic Rock Intersection

- Business analogy: In geological survey matching, field teams collect rock age samples from volcanic and non-volcanic strata. To calibrate overlapping eras, the system must compute the multiset intersection of sample ages and report them from oldest to youngest.

## Problem

Given two integer arrays `volcanicAges` and `nonVolcanicAges`, find all ages that appear in both arrays.

- **Conditions**:
  - If an age appears `countA` times in `volcanicAges` and `countB` times in `nonVolcanicAges`, it must appear `min(countA, countB)` times in the result.
  - The final output must be sorted in **descending** order (largest to smallest).
- **Flow**:
  1. Count frequencies of each age in `volcanicAges` using a frequency map.
  2. Scan `nonVolcanicAges`; whenever an age has remaining count `> 0`, append it to the result and decrement its count.
  3. Sort the collected intersection in descending order.
- **What It Looks For**: A descending-sorted `[]int` containing the multiset intersection of both arrays.

### Signature

```go
func VolcanicRockIntersection(volcanicAges []int, nonVolcanicAges []int) []int
```

### Constraints

- $0 \le \text{len}(\text{volcanicAges}), \text{len}(\text{nonVolcanicAges}) \le 10^5$
- $0 \le \text{age} \le 10^9$

### Worked Example

Input: `volcanicAges = [7, 1, 5, 5, 2]`, `nonVolcanicAges = [5, 7, 5, 9]`

```mermaid
flowchart LR
    V["volcanicAges: {7:1, 1:1, 5:2, 2:1}"] --> Scan["Scan nonVolcanicAges [5, 7, 5, 9]"]
    Scan --> Collect["Collected: [5, 7, 5]"]
    Collect --> Sort["Sort Descending: [7, 5, 5]"]
```

- `5` appears twice in both -> `min(2, 2) = 2` copies.
- `7` appears once in both -> `min(1, 1) = 1` copy.
- Sorted descending -> `[7, 5, 5]`.

## 解題口訣

> **口訣:** 先用 Hash Map 統計第一組陣列出現次數, 再掃描第二組陣列於次數大於 0 時收入結果並遞減計數, 最後將交集由大到小排序.

## Sub-problems

1. Multiset frequency intersection and descending sort -> `multiset_intersector.go` (`MultisetIntersector`), $O(N + M + K \log K)$ time, $O(N)$ space.
2. Entry point exposing judge API -> `volcanic_rock_intersection.go` (`VolcanicRockIntersection`), $O(N + M + K \log K)$ time.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `map[int]int` | Age -> remaining frequency in `volcanicAges` | Enables $O(1)$ average-case lookup and decrement during scan | $O(N)$ space, $O(1)$ per lookup |

## Solving Direction

- A brute-force nested scan takes $O(N \cdot M)$ time and requires visited markers to handle duplicates.
- Storing frequencies in a hash map reduces matching to a single linear pass over the second slice.
- Sorting only the matched intersection of size $K \le \min(N, M)$ keeps the sort cost minimal before returning descending order.

## Composition

```mermaid
flowchart LR
    Client["Client / Judge API"] --> Entry["VolcanicRockIntersection"]
    Entry --> Intersector["MultisetIntersector.IntersectDescending"]
    Intersector --> Output["Descending Multiset Slice"]
```

## Edge Cases

- Either or both slices empty -> returns empty slice `[]int{}`.
- No common elements -> returns empty slice `[]int{}`.
- Duplicate counts differ (`[5, 5, 5]` vs `[5, 5]`) -> returns `[5, 5]`.
- All elements identical -> returns all `min(N, M)` copies.
