---
platform: leetcode
level: medium
company: citadel
number: LC-380
time_complexity: O(1) average per operation
space_complexity: O(N)
---

# Insert Delete GetRandom O(1)

- Business analogy: An order-routing pool maintains active instrument IDs and must support adding, cancelling, and uniformly sampling an active ID in constant time.

## Problem

Design a `RandomizedSet` data structure that supports `Insert`, `Remove`, and `GetRandom` operations, each running in average $O(1)$ time complexity.

- **Conditions**:
  - `Insert(value)`: inserts `value` if not already present and returns `true`; returns `false` if already present.
  - `Remove(value)`: removes `value` if present and returns `true`; returns `false` if absent.
  - `GetRandom()`: returns a uniformly random element from the current set (guaranteed to be called only when the set is non-empty).
- **Flow**:
  1. On `Insert`, check `indexByVal[value]`; if absent, append `value` to `values` and record its index.
  2. On `Remove`, look up `targetIdx := indexByVal[value]`, overwrite `values[targetIdx]` with `lastVal`, update `indexByVal[lastVal] = targetIdx`, pop the last element of `values`, and delete `value` from `indexByVal`.
  3. On `GetRandom`, return `values[rand.IntN(len(values))]`.
- **What It Looks For**: Boolean results for `Insert`/`Remove`, and a uniformly distributed random `int` for `GetRandom`.

### Signature

```go
func NewRandomizedSet() *RandomizedSet
func (set *RandomizedSet) Insert(value int) bool
func (set *RandomizedSet) Remove(value int) bool
func (set *RandomizedSet) GetRandom() int
```

### Constraints

- $-2^{31} \le \text{value} \le 2^{31} - 1$
- At most $2 \times 10^5$ calls will be made to `Insert`, `Remove`, and `GetRandom`.

### Worked Example

Operations: `Insert(10)`, `Insert(20)`, `Insert(10)`, `Remove(10)`, `GetRandom()`

```mermaid
flowchart LR
    I1["Insert(10): values=[10], map={10:0} -> true"] --> I2["Insert(20): values=[10,20], map={10:0,20:1} -> true"]
    I2 --> I3["Insert(10): exists -> false"]
    I3 --> R1["Remove(10): swap 10 with 20, pop -> values=[20], map={20:0} -> true"]
```

- After `Remove(10)`, `GetRandom()` returns `20`.

## 解題口訣

> **口訣:** 陣列配雜湊表各司其職: 陣列支援 O(1) 隨機取樣, 刪除時把目標跟尾元素交換後再 pop, 並同步更新尾元素索引.

## Sub-problems

1. Swap-and-Pop Contiguous Array + Index Map -> `randomized_set.go` (`RandomizedSet`), $O(1)$ average time, $O(N)$ space.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `values` | `[]int` contiguous elements | O(1) uniform random index access | $O(N)$ space |
| `indexByVal` | `map[int]int` | O(1) membership check and swap-with-last removal | $O(N)$ space |

## Solving Direction

- A hash map alone cannot sample uniformly in $O(1)$; a slice alone cannot delete an arbitrary element in $O(1)$.
- Pairing both via swap-with-last gives $O(1)$ for all three operations.

## Composition

```mermaid
flowchart LR
    Client["main.go"] --> RS["RandomizedSet"]
    RS --> Slice["values []int"]
    RS --> Map["indexByVal map[int]int"]
```

## Edge Cases

- Removing the last element itself: update `indexByVal[lastVal]` before deleting `value` so the delete wins when `targetIdx == lastIdx`.
- Inserting an already-present value: return `false` without duplicating.
