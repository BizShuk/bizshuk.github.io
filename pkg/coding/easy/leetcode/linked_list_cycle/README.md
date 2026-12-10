---
platform: general
level: easy
number: LC-141
time_complexity: easy O(N x N) -> hard O(N)
space_complexity: easy O(N) -> hard O(1)
---

# Linked List Cycle

general (from an interview question bank), easy, Data Structures & Algorithms. Same question as LeetCode 141. Business analogy: a courier following forwarding addresses from one office to the next; they either reach an office with no forwarding address, or they are going in circles. Two couriers, one twice as fast, prove the circle without keeping a logbook: on a loop the fast one eventually walks in behind the slow one.

## Problem

Given the head of a singly linked list, return `true` if some node's `next` pointer points back to an earlier node (a cycle), otherwise `false`.

```go
type ListNode struct {
    Val  int
    Next *ListNode
}

func HasCycle(head *ListNode) bool
```

Constraints (assumed, typical for this question): up to `10⁴` nodes, values are arbitrary and may repeat, so a node is identified by its **pointer**, never by its value.

Challenge 1: `O(n)` time. Challenge 2: `O(1)` extra space.

Example: `3 -> 2 -> 0 -> -4`, and `-4.Next` points back to the node `2` (tail joins index `1`). Walking never reaches `nil`, so the answer is `true`.

## 解題口訣

> **口訣:** 快慢雙指標同時從 head 出發, 慢走 1 步快走 2 步; 若快指標撞到 nil 則無環, 若兩指標以位址相等重逢則必有環.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `ListNode` | value + `next` pointer | the judge's input shape | - |
| `ListBuilder` | nodes created so far | builds the judge's `(values, pos)` encoding into real pointers, including the back edge | `O(n)` build |
| `map[*ListNode]struct{}` visited set | every node already walked | "have I been here before?" by identity in one lookup (Challenge 1) | `O(1)` average per node, `O(n)` space |
| two pointers (slow, fast) | current position of each runner | on a cycle the gap shrinks by one per step, so they must meet (Challenge 2) | `O(1)` per step, `O(1)` space |

## Solving Direction

- A list without a cycle ends in `nil`; with a cycle, the walk never ends. The question is how to notice the second case in finite time.
- Visited set: stop at the first node seen twice. Meets Challenge 1, costs `O(n)` memory.
- Floyd's tortoise and hare: `slow` moves 1, `fast` moves 2. Without a cycle `fast` hits `nil`; with a cycle, once both are inside the loop the distance between them drops by 1 each step, so they meet within one lap. Meets both challenges.
- Invariant for Floyd: `fast` is always at an even step, `slow` at half of it; check `fast` and `fast.Next` before advancing, so the walk never dereferences `nil`.
- Naive "walk up to `n+1` steps" needs `n`, which the judge never gives; comparing values instead of pointers is wrong because values repeat.

## Sub-problems

1. Turn `(values, pos)` into linked nodes with the tail joined to index `pos` -> `list_builder.go` (`ListBuilder.Append`, `ListBuilder.Build`), `O(n)`.
2. Decide the cycle by remembering visited nodes -> `visited_set_detector.go` (`VisitedSetDetector.HasCycle`), `O(n)` time, `O(n)` space.
3. Decide the cycle with two runners at different speeds -> `floyd_detector.go` (`FloydDetector.HasCycle`), `O(n)` time, `O(1)` space.
4. Expose the judge's `hasCycle` with the detector that meets both challenges -> `floyd_detector.go` (`HasCycle`).

## Composition

`ListNode` lives alone in `list_node.go`; both the builder and the detectors only read or link it. `CycleDetector` (`cycle_detector.go`) is a Strategy with two implementations: `VisitedSetDetector` and `FloydDetector`. `HasCycle` builds a `FloydDetector` and delegates. Tests run every case against both strategies, and build inputs through `ListBuilder`, so no test hand-wires pointers.

Variants swap one piece:

- Linked List Cycle II (return the node where the cycle starts) -> extend `FloydDetector`: after the meeting, move one pointer to `head` and step both by 1 until they meet again.
- Cycle length -> after the meeting, walk `slow` once around the loop and count.
- Happy Number / functional graph `x -> f(x)` -> keep Floyd, replace `.Next` with `f`.

## Edge Cases

- Platform example verbatim: `[3, 2, 0, -4]`, `pos = 1` -> `true`.
- Empty list (`head == nil`) -> `false`.
- Single node without cycle -> `false`; single node pointing to itself (`pos = 0`) -> `true`.
- Two nodes, tail back to head -> `true`; two nodes, no cycle -> `false`.
- Cycle covering the whole list (`pos = 0`) and a cycle only on the last node (`pos = n-1`, self loop).
- Repeated values without a cycle (`[1, 1, 1, 1]`, `pos = -1`) -> `false`; guards against comparing by value.
- Large input (`n = 10⁵`, cycle at the tail and no cycle) guarded by `testing.Short()`.
