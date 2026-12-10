---
platform: leetcode
level: easy
number: LC-21
time_complexity: easy O((M + N) log(M + N)) -> hard O(M + N)
space_complexity: easy O(M + N) -> hard O(1)
---

# Merge Two Sorted Lists

LeetCode 21, easy, Linked List. <https://leetcode.com/problems/merge-two-sorted-lists/>. Business analogy: two sorted queues at a ticket gate merge into one line; the usher only looks at the two people at the front, waves the earlier one through, and nobody is re-ticketed (nodes are re-linked, never copied).

## Problem

Given the heads of two sorted (non-decreasing) singly linked lists `list1` and `list2`, merge them into one sorted list made by **splicing** the existing nodes together, and return its head.

```go
type ListNode struct {
    Val  int
    Next *ListNode
}

func MergeTwoLists(list1 *ListNode, list2 *ListNode) *ListNode
```

Constraints: each list has `0..50` nodes, `-100 <= Node.val <= 100`, both lists sorted in non-decreasing order.

Example: `list1 = [1,2,4]`, `list2 = [1,3,4]` -> `[1,1,2,3,4,4]`.

## 解題口訣

> **口訣:** 建 sentinel 虛擬頭節點省去空串列特判, 雙指標比較串列前端接上較小節點並前移, 一邊走完直接掛上另一邊剩餘串列.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `ListNode` | value + `next` pointer | the judge's input and output shape | - |
| `Splicer` (sentinel head + tail pointer) | the merged list built so far | appending a node is one pointer write; the sentinel removes the "is the result still empty?" branch | `O(1)` per append, `O(1)` space |
| two cursors (`a`, `b`) | the front node of each remaining input | the next output node is always one of the two fronts | `O(1)` per comparison |

## Solving Direction

- Invariant: the splicer holds the smallest `k` nodes in sorted order; `a` and `b` point at the smallest remaining node of each input.
- Greedy step: compare the two fronts, splice the smaller one (take `a` on ties, keeping the merge stable), advance that cursor.
- When one input runs out, the other's remainder is already sorted and all its values are `>=` the tail, so attach it in one pointer write.
- Naive "collect values, sort, rebuild" is `O(n log n)` and allocates new nodes, which breaks the splicing requirement.

## Sub-problems

1. Build a list by appending existing nodes without special-casing the first one -> `splicer.go` (`Splicer.Append`, `Splicer.Attach`, `Splicer.Head`), `O(1)` each.
2. Choose which front goes next and walk both inputs -> `merger.go` (`Merger.Merge`), `O(m + n)` time, `O(1)` extra space.
3. Expose the judge's `mergeTwoLists` -> `merger.go` (`MergeTwoLists`).
4. Turn slices into lists and back for tests -> `list_codec.go` (`FromSlice`, `ToSlice`), `O(n)`.

## Composition

`ListNode` lives alone in `list_node.go`. `Merger` owns the comparison loop and writes only through a `Splicer`, so it never touches the sentinel or the tail. `MergeTwoLists` builds a `Merger` and delegates. Tests build inputs with `FromSlice` and read results with `ToSlice`, and separately check that every output node is one of the input nodes.

Variants swap one piece:

- Merge k Sorted Lists (LC 23) -> keep `Splicer`; replace the two-way compare in `Merger` with a min-heap of fronts, or merge pairwise with this `Merger` (divide and conquer, `O(N log k)`).
- Descending inputs -> flip the comparison in `Merger` (introduce a comparator only when this second order is actually needed).
- Merge Sorted Array (LC 88, in-place on arrays) -> same greedy, fill from the back; no list components reused.

## Edge Cases

- Platform example verbatim: `[1,2,4]` + `[1,3,4]` -> `[1,1,2,3,4,4]`.
- Both empty -> empty.
- One empty -> the other list, returned as is.
- All of `list1` smaller than `list2` (and the reverse) -> concatenation.
- Equal values across lists -> ties keep `list1`'s node first (stable).
- Negative values and duplicates within one list.
- Interleaved lists of different lengths.
- Output nodes are the input nodes (splicing, no new nodes allocated).
