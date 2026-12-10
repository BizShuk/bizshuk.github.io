---
platform: general
level: medium
number: LC-56
time_complexity: easy O(N x N) -> hard O(N log N)
space_complexity: easy O(N) -> hard O(N)
---

# Merge Intervals

general (from Interview Query), medium, Data Structures & Algorithms. Business analogy: collapsing a day of overlapping meeting bookings into the blocks of time a room is actually busy.

## Problem

An interval `[start, end]` covers every number from `start` to `end` inclusive. Given a collection of intervals, merge all overlapping intervals and return the result ordered by start.

```go
func Merge(intervals [][]int) [][]int
```

Constraints (assumed): `0 <= len(intervals) <= 10^5`, each interval has `start <= end`, values fit in `int`, input may be unsorted.

Example: `[[1,3],[2,6],[8,10],[15,18]]` → `[[1,6],[8,10],[15,18]]`, because `[1,3]` and `[2,6]` overlap into `[1,6]`.

## 解題口訣

> **口訣:** 先依起點排序讓重疊區間相鄰; 掃描時若新起點不超過前塊終點就用 `max` 撐大右界, 否則另開新塊.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `Interval` value type | one `[start, end]` pair | names the overlap and extend rules instead of indexing `[0]`/`[1]` everywhere | `O(1)` overlap check / extend |
| slice sorted by start | the input, ascending start | after sorting, anything that overlaps the current block is adjacent to it | `O(n log n)` sort |
| result slice used as a stack | merged blocks, last one still open | only the last block can still grow, so the sweep touches only its top | `O(1)` amortised push / extend top |

## Solving Direction

- Sort by start; then keep the invariant that every block in the result except the last is final.
- Sweep: if the next interval starts at or before the last block's end (inclusive, so `[1,4]`+`[4,5]` touch and merge), extend that block's end to `max(end)`; otherwise push a new block.
- `max` matters: a contained interval (`[1,4]` then `[2,3]`) must not shrink the block.
- Naive pairwise merging repeats until no pair overlaps: `O(n^2)` per pass and up to `n` passes, which TLEs at `10^5`.

## Sub-problems

1. Represent an interval and its overlap / extend rules → `interval.go` (`Interval`: `Overlaps`, `Extend`), `O(1)` each.
2. Order intervals so overlaps become adjacent → `interval.go` (`SortByStart`), `O(n log n)`.
3. Sweep sorted intervals into merged blocks → `merger.go` (`Merger`: `Add`, `Result`), `O(n)` total.
4. Convert the judge's `[][]int` to and from `Interval` and wire the steps → `merge_intervals.go` (`Merge`), `O(n)` plus the sort.

## Composition

`Merge` converts `[][]int` to `[]Interval`, calls `SortByStart`, feeds each interval to a `Merger`, and converts `Result()` back. `Merger` assumes sorted input and never sorts; `Interval` knows nothing about the sweep. Variants: "insert one interval into an already merged list" reuses `Merger` and skips the sort; "merge only strictly overlapping (touching ends stay separate)" changes `Interval.Overlaps` alone.

## Edge Cases

- The four platform examples verbatim.
- Touching ends (`[1,4]`,`[4,5]`) merge.
- Contained interval does not shrink the block.
- Unsorted input (`[[8,10],[1,3],[2,6]]`).
- Empty input returns empty; single interval returns itself.
- Chain merge where each interval overlaps only the previous one.
- Point intervals (`[5,5]`) and negative values.
- Input slice is not mutated.
- `10^5` intervals finish fast (guarded by `testing.Short()`).
