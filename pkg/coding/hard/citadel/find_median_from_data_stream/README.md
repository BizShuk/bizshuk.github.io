---
platform: leetcode
level: hard
company: citadel
number: LC-295
time_complexity: easy O(N log N) -> hard O(log N) per AddNum, O(1) FindMedian
space_complexity: O(N)
---

# Find Median from Data Stream

- Business analogy: In a real-time market tick feed, a trading engine must continuously ingest incoming order prices and report the running median price in $O(1)$ time without re-sorting the entire history.

## Problem

Design a `MedianFinder` data structure that ingests a stream of integers and computes the median of all elements seen so far.

- **Conditions**:
  - `AddNum(value)` inserts a single integer (positive, zero, or negative; duplicates allowed) into the stream.
  - `FindMedian()` is only called when at least one element has been added.
  - If the total count of elements is odd, the median is the middle element; if even, it is the arithmetic mean of the two middle elements (`float64`).
- **Flow**:
  1. Push the incoming `value` into `lowerHalf` (a Max-Heap storing the smaller half of elements).
  2. Pop the maximum from `lowerHalf` and push it into `upperHalf` (a Min-Heap storing the larger half) to preserve `max(lowerHalf) <= min(upperHalf)`.
  3. If `upperHalf.Len() > lowerHalf.Len()`, pop the minimum from `upperHalf` and push it back into `lowerHalf` so `lowerHalf` holds at most one more element than `upperHalf`.
  4. On `FindMedian()`, return `lowerHalf.Peek()` if `lowerHalf.Len() > upperHalf.Len()`, otherwise average `lowerHalf.Peek()` and `upperHalf.Peek()`.
- **What It Looks For**: The running median as a `float64` after any sequence of `AddNum` and `FindMedian` calls.

### Signature

```go
func NewMedianFinder() *MedianFinder
func (finder *MedianFinder) AddNum(value int)
func (finder *MedianFinder) FindMedian() float64
```

### Constraints

- $-10^5 \le \text{value} \le 10^5$
- At most $5 \times 10^4$ calls will be made to `AddNum` and `FindMedian`.

### Worked Example

Input stream: `[5, 15, 1, 3]`

```mermaid
flowchart LR
    S1["Add 5: lower=[5], upper=[] -> median 5.0"] --> S2["Add 15: lower=[5], upper=[15] -> median 10.0"]
    S2 --> S3["Add 1: lower=[5,1], upper=[15] -> median 5.0"]
    S3 --> S4["Add 3: lower=[3,1], upper=[5,15] -> median 4.0"]
```

- After `[5, 15, 1, 3]`, `lowerHalf` top is `3` and `upperHalf` top is `5`, yielding `(3 + 5) / 2.0 = 4.0`.

## 解題口訣

> **口訣:** 維護左大頂堆 (存較小半邊) 與右小頂堆 (存較大半邊), 新數字先入左堆再把左堆頂轉入右堆, 若右堆較長再移回左堆保持兩堆大小差不超過 1.

## Sub-problems

1. Balanced Dual-Heap Stream Partitioning -> `median_finder.go` (`MedianFinder`), $O(\log N)$ per `AddNum`, $O(1)$ per `FindMedian`, $O(N)$ space.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `MaxHeap` | lower half of stream | O(1) access to largest element in lower half | $O(\log N)$ push/pop |
| `MinHeap` | upper half of stream | O(1) access to smallest element in upper half | $O(\log N)$ push/pop |

## Solving Direction

- Maintain two invariants: every element in `lowerHalf` is $\le$ every element in `upperHalf`, and `0 <= lowerHalf.Len() - upperHalf.Len() <= 1`.
- Routing every new element through `lowerHalf` then `upperHalf` automatically places it on the correct side without explicit value comparisons.

## Composition

```mermaid
flowchart LR
    Client["main.go / Stream Caller"] --> MF["MedianFinder"]
    MF --> Lower["ds.MaxHeap (lowerHalf)"]
    MF --> Upper["ds.MinHeap (upperHalf)"]
```

## Edge Cases

- Single element in stream: return `float64(lowerHalf.Peek())`.
- Negative numbers and duplicates: handled identically by heap ordering.
