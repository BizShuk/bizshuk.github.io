---
platform: general
level: medium
number: LC-146
time_complexity: easy O(C) -> hard O(1)
space_complexity: easy O(C) -> hard O(C)
---

# Implement LRU Cache

general (from Interview Query), hard, Data Structures & Algorithms. Business analogy: an in-memory hot set in front of a slow disk, keeping only the `n` records touched most recently.

## Problem

Build `LRUCache(n)` with `set(key, value)` (insert or update) and `get(key)` (return the value or nothing). When a new key would exceed `n` items, evict the least recently used one. An item is "used" whenever it is set, retrieved, or updated. Both methods must run in `O(1)`.

```go
func NewLRUCache(capacity int) *LRUCache
func (cache *LRUCache) Set(key, value string)
func (cache *LRUCache) Get(key string) (string, bool) // false = Python None
```

Constraints (assumed): `n >= 0`, keys and values are strings, number of operations up to `10^5`.

Example: with `n = 2`, `set(user1, Alex)`, `set(user2, Brian)`, `set(user3, Chris)` evicts `user1`, so `get(user1)` is `None`, `get(user2)` is `Brian`, `get(user3)` is `Chris`.

## 解題口訣

> **口訣:** 雜湊表查節點, 哨兵雙向鏈結維護新舊序; 存取與更新一律移至隊頭, 滿載時淘汰隊尾最久未用.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `map[string]*entry` index | key -> list node | key lookup without walking the list | `O(1)` get / insert / delete |
| doubly linked list with one sentinel | entries ordered most -> least recent | a known node can be unlinked and relinked at the front without shifting; the tail is always the eviction victim | `O(1)` push front / remove / back |

## Solving Direction

- Invariant: the list holds exactly the keys in the index, front = most recent, back = least recent.
- Every `Get` hit and every `Set` moves the node to the front; `Set` of a new key past capacity removes the back node and its index key.
- An array or slice keeps order but moving an item to the front is `O(n)`; scanning for the oldest timestamp is `O(n)` too. The map gives the node, the linked list makes moving it `O(1)`.
- The sentinel node makes head and tail the same case, so no `nil` checks on insert or remove.

## Sub-problems

1. Keep entries in recency order with `O(1)` move-to-front and pop-oldest → `dlist.go` (`dlist`: `PushFront`, `Remove`, `MoveToFront`, `Back`), `O(1)` each.
2. Find the node of a key in `O(1)` → `map[string]*entry` inside `lru_cache.go`, `O(1)`.
3. Keep map and list in sync, enforce capacity → `lru_cache.go` (`LRUCache`: `Get`, `Set`), `O(1)` each.

## Composition

`LRUCache` owns the index and a `dlist`. `Get` looks up the index and calls `MoveToFront`. `Set` updates in place and moves to front, or inserts at the front and, if `len(index) > cap`, removes `Back()` from both list and index. The list never reads values or keys; the cache never touches `prev`/`next`. A variant with a different eviction rule (LFU, TTL) swaps the ordering component: introduce an eviction-policy interface at that point, not before.

## Edge Cases

- Platform example verbatim: third insert evicts the first.
- `Get` promotes: a read item survives the next eviction.
- `Set` on an existing key updates the value, promotes it, and never evicts.
- Capacity `1`: every new key evicts the previous one.
- Capacity `0`: `Set` stores nothing, `Get` always misses.
- `Get` of a never-set key misses without changing order.
- Empty-string value is a hit, distinct from a miss.
