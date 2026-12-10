---
platform: leetcode
level: medium
company: bytedance
number: LC-146
time_complexity: O(1) per Get and Put
space_complexity: O(Capacity)
---

# LRU Cache

- Business analogy: A bounded in-memory cache that serves key lookups and evicts the least-recently-accessed key in constant time when full.

## Problem

Design an `LRUCache` with fixed positive `capacity` supporting `Get(key)` and `Put(key, value)` in $O(1)$ average time.

- **Conditions**:
  - `Get(key)` returns the stored value if `key` exists and marks it as most recently used; otherwise returns `-1`.
  - `Put(key, value)` updates `value` if `key` exists (and marks it most recently used); otherwise inserts `(key, value)`.
  - If inserting a new key exceeds `capacity`, the least recently used key must be evicted first.
- **Flow**:
  1. Look up `key` in `nodeByKey` (`map[int]*cacheNode`).
  2. On hit (`Get` or `Put`), unlink the node from the doubly-linked list and insert it right after sentinel `head`.
  3. On `Put` miss: if `len(nodeByKey) == capacity`, unlink `tail.prev` and delete its key from `nodeByKey`; then allocate a new node, insert after `head`, and store in `nodeByKey`.
- **What It Looks For**: For `Get`, the integer value or `-1` on miss; for `Put`, in-place cache state updates with strict capacity and LRU eviction.

### Signature

```go
func NewLRUCache(capacity int) *LRUCache
func (cache *LRUCache) Get(key int) int
func (cache *LRUCache) Put(key, value int)
```

### Constraints

- $1 \le \text{capacity} \le 3000$
- $0 \le \text{key} \le 10^4$, $0 \le \text{value} \le 10^5$
- At most $2 \times 10^5$ calls to `Get` and `Put`.

### Worked Example

Input: `capacity = 2`, `Put(1, 10)`, `Put(2, 20)`, `Get(1)`, `Put(3, 30)`, `Get(2)`, `Get(3)`

```mermaid
flowchart LR
    P1["Put(1,10), Put(2,20): order [2, 1]"] --> G1["Get(1)=10: order [1, 2]"]
    G1 --> P3["Put(3,30): evicts LRU 2 -> order [3, 1]"]
    P3 --> G2["Get(2)=-1, Get(3)=30"]
```

- Output: `10`, `-1`, `30`.

## 解題口訣

> **口訣:** HashMap 負責 O(1) 定位節點, 雙哨兵雙向鏈結串列維持最近使用順序: 命中移到 head 後, 滿載先刪 tail 前最舊節點.

## Sub-problems

1. O(1) Key Lookup + Sentinel Doubly-Linked List -> `lru_cache.go` (`LRUCache`), $O(1)$ per operation, $O(C)$ space.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `nodeByKey` | `map[int]*cacheNode` | O(1) lookup by key | $O(C)$ space |
| `head`, `tail` | sentinel doubly-linked list | O(1) move-to-front and tail eviction | $O(C)$ space |

## Solving Direction

- Sentinel `head` and `tail` nodes eliminate nil checks during node unlinking and front insertion.

## Composition

```mermaid
flowchart LR
    Client["main.go"] --> Cache["LRUCache"]
    Cache --> Map["nodeByKey map[int]*cacheNode"]
    Cache --> DLL["head <-> ... <-> tail"]
```

## Edge Cases

- `Put` on an existing key: updates value and moves node to front without evicting.
- Capacity `1`: single node is both MRU and LRU.
