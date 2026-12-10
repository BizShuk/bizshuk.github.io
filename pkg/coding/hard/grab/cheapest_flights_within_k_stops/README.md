---
platform: leetcode
level: hard
company: grab
number: LC-787
time_complexity: O(K * E)
space_complexity: O(V)
---

# Cheapest Flights Within K Stops

- Business analogy: In a regional ride/route pricing engine, find the lowest-cost path from `src` to `dst` using at most `maxStops` intermediate transfers.

## Problem

Given `numCities` (numbered `0` to `numCities - 1`), directed `flights` (`[fromCity, toCity, price]`), origin `src`, destination `dst`, and `maxStops`, find the cheapest route price from `src` to `dst` with at most `maxStops` intermediate stops.

- **Conditions**:
  - At most `maxStops` intermediate stops means at most `maxStops + 1` flight edges.
  - No self-loops or negative flight prices; multiple flights between the same pair are not present.
  - If no route exists within `maxStops`, return `-1`.
- **Flow**:
  1. Initialize `dist[src] = 0` and all other cities to `+INF`.
  2. Run `maxStops + 1` iterations; in each iteration copy `dist` into `nextDist`.
  3. Relax every flight `[u, v, price]`: if `dist[u] + price < nextDist[v]`, update `nextDist[v]`.
  4. Set `dist = nextDist` at the end of each iteration.
  5. Return `dist[dst]` if `< +INF`, else `-1`.
- **What It Looks For**: An integer representing the minimum total flight price, or `-1` if `dst` is unreachable within `maxStops` stops.

### Signature

```go
func FindCheapestPrice(numCities int, flights [][]int, src, dst, maxStops int) int
```

### Constraints

- $1 \le \text{numCities} \le 100$
- $0 \le \text{len}(\text{flights}) \le \text{numCities} \times (\text{numCities} - 1) / 2$
- $1 \le \text{price} \le 10^4$, $0 \le \text{maxStops} < \text{numCities}$

### Worked Example

Input: `numCities = 4`, `flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]]`, `src = 0`, `dst = 3`, `maxStops = 1`

```mermaid
flowchart LR
    I0["Init: dist=[0, INF, INF, INF]"] --> I1["Iter 1 (1 edge): dist=[0, 100, INF, INF]"]
    I1 --> I2["Iter 2 (2 edges): 0->1->3 costs 700 -> dist[3]=700"]
```

- Output: `700` (path `0 -> 1 -> 2 -> 3` costs `400` but uses 2 stops `> maxStops`).

## 解題口訣

> **口訣:** 雙緩衝 Bellman-Ford 跑 K+1 輪, 每輪只讀上一輪 dist 寫入 nextDist, 嚴格限制每步只多飛一條邊.

## Sub-problems

1. Double-Buffered Bellman-Ford `(K+1)`-Step Relaxation -> `cheapest_flights.go` (`FindCheapestPrice`), $O(K \cdot E)$ time, $O(V)$ space.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `dist` / `nextDist` | `[]int` | double-buffered distances prevent cascading >1 edge per step | $O(V)$ space |

## Solving Direction

- Reading exclusively from `dist` and writing to `nextDist` strictly enforces the hop-count cap of 1 edge per iteration.

## Composition

```mermaid
flowchart LR
    Client["main.go"] --> Entry["FindCheapestPrice"]
    Entry --> BF["Double-Buffered Bellman-Ford"]
```

## Edge Cases

- `dst` unreachable within `maxStops`: return `-1`.
- `maxStops == 0`: only direct flights from `src` to `dst` are considered.
