---
platform: hackerrank
level: medium
company: govtech
time_complexity: easy O(2^N) -> hard O(N x P)
space_complexity: easy O(N x P) -> hard O(P)
---

# Book Store Articles

- Business analogy: In a curated learning platform, a subscriber has a daily reading budget `pageLimit`. Each article must be read twice (first pass + review pass, costing `2 * articlePages[i]` pages) to earn its full intellectual value `intellectualValue[i]`. The recommender selects a subset of articles that maximizes total intellectual value within the daily budget.

## Problem

Given two integer arrays `articlePages` and `intellectualValue` of length `N`, and a daily page budget `pageLimit`:

- **Conditions**:
    - Reading article `i` grants `intellectualValue[i]` only if it is read **twice**, consuming `2 * articlePages[i]` pages.
    - Each article can be selected at most once (0-1 Knapsack).
    - Partial reading yields `0` intellectual value.
- **Flow**:
    1. Reduce the daily page budget by half: `effectiveCapacity = pageLimit / 2`, because every selected article costs `2 * articlePages[i]`.
    2. Maintain a 1D DP array `bestValue[cap]` storing the maximum value achievable with `cap` single-pass pages.
    3. For each article `(pages, value)`, iterate `cap` **backward** from `effectiveCapacity` down to `pages` and update `bestValue[cap] = max(bestValue[cap], bestValue[cap - pages] + value)`.
- **What It Looks For**: Maximum achievable total intellectual value within `pageLimit`.

### Signature

```go
func MaxIntellectualValue(articlePages []int, intellectualValue []int, pageLimit int) int
```

### Constraints

- $1 \le N \le 10^3$
- $1 \le \text{articlePages}[i] \le 10^3$
- $0 \le \text{intellectualValue}[i] \le 10^5$
- $0 \le \text{pageLimit} \le 10^4$

### Worked Example

Input: `articlePages = [1, 4, 6, 3]`, `intellectualValue = [1, 4, 5, 3]`, `pageLimit = 10` (`effectiveCapacity = 5`)

```mermaid
flowchart LR
    Init["bestValue = [0,0,0,0,0,0]"] --> A0["Article 0 (w=1, v=1): [0,1,1,1,1,1]"]
    A0 --> A1["Article 1 (w=4, v=4): [0,1,1,1,4,5]"]
    A1 --> A2["Article 2 (w=6, v=5): skipped (w > 5)"]
    A2 --> A3["Article 3 (w=3, v=3): [0,1,1,3,4,5] -> Answer 5"]
```

- Selecting articles `0` (2 pages, val 1) and `1` (8 pages, val 4) uses `10` pages and yields `5`.

## 解題口訣

> **口訣:** 每篇必讀兩次等價於將預算減半 `pageLimit / 2`, 再套用 0-1 背包一維 DP 倒序更新容量即可最大化知識價值.

## Sub-problems

1. 0-1 Knapsack capacity reduction & 1D rolling DP -> `article_knapsack.go` (`ArticleKnapsackPlanner`), $O(N \cdot P)$ time, $O(P)$ space.
2. Entry point exposing judge API -> `book_store_articles.go` (`MaxIntellectualValue`), $O(N \cdot P)$ time.

## Data Structures

| Structure             | Stores                                                                | Why it fits                                                                                      | Cost                              |
| --------------------- | --------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ | --------------------------------- |
| `[]int` (`bestValue`) | Max intellectual value for each single-pass capacity `0..pageLimit/2` | Halving capacity cuts DP table size in half; reverse iteration prevents reusing the same article | $O(P)$ space, $O(N \cdot P)$ time |

## Solving Direction

- Exhaustive subset search takes $O(2^N)$ time and TLEs.
- Since every item weight is `2 * articlePages[i]`, halving `pageLimit` to `pageLimit / 2` preserves exact feasibility while halving memory and loop bounds.
- Iterating `cap` downward guarantees each article contributes at most once per DP state.

## Composition

```mermaid
flowchart LR
    Client["Client / Judge API"] --> Entry["MaxIntellectualValue"]
    Entry --> Planner["ArticleKnapsackPlanner.MaximizeValue"]
    Planner --> Output["Maximum Intellectual Value"]
```

## Edge Cases

- `pageLimit <= 1` (since `effectiveCapacity == 0`) -> returns `0` unless an article has `0` pages.
- Empty slices or mismatched lengths -> returns `0`.
- Single article fitting within budget -> returns its `intellectualValue[0]`.
- All articles exceed `pageLimit / 2` -> returns `0`.
