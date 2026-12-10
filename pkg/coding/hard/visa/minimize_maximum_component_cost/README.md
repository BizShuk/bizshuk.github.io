---
platform: leetcode
number: 3613
company: visa
level: hard
time_complexity: easy O((V + E) log(max_W)) -> medium O(E log(max_W) * alpha(V)) -> hard O(E log E + E alpha(V))
space_complexity: O(V + E)
---

# Minimize Maximum Component Cost (Network Partition to Minimize Latency)

- Company: visa (Visa OA / Technical Screening), platform: leetcode (3613), level: medium
- Business analogy: In Visa's global transaction routing mesh, data centers and clearing relays communicate across terrestrial and trans-continental fiber links with varying transmission latencies. To meet sub-second authorization SLAs, the network topology can be partitioned into at most $k$ autonomous regional clusters. Cutting high-latency cross-border links lowers internal communication overhead, but graph partitioning cannot exceed the $k$ regional boundary quota. The goal is to determine the optimal cuts such that the maximum edge latency within any remaining region is minimized.

## Problem

You are given an undirected graph with `nodeCount` nodes (indexed from `0` to `nodeCount - 1`) and a 2D integer array `networkEdges`, where each edge is represented as `[source, destination, latency]`. You are also given an integer `maxRegions` ($k$).

You can remove any number of edges such that the resulting graph contains **at most `maxRegions` connected components (regions)**.

The cost (latency) of each region is defined as the **maximum latency** among all remaining edges in that region. If a region has only one node or no edges, its latency is `0`.

Return the **minimum possible value** of the maximum latency among all regions.

```go
// Primary Entry Point & Kruskal Greedy Contraction (Optimal)
func MinimizeMaximumComponentCost(nodeCount int, networkEdges [][]int, maxRegions int) int

// Alternative Strategy Solvers
func MinimizeMaximumLatencyBinarySearchDSU(nodeCount int, networkEdges [][]int, maxRegions int) int
func MinimizeMaximumLatencyBinarySearchBFS(nodeCount int, networkEdges [][]int, maxRegions int) int
func MinimizeMaximumLatencyPrimMST(nodeCount int, networkEdges [][]int, maxRegions int) int
func MinimizeMaximumLatencyDiscreteBinarySearch(nodeCount int, networkEdges [][]int, maxRegions int) int
```

### Constraints

- $1 \le \text{nodeCount} \le 10^5$
- $0 \le \text{len(networkEdges)} \le 2 \times 10^5$
- $1 \le \text{maxRegions} \le \text{nodeCount}$
- $0 \le \text{latency} \le 10^9$

---

## 解題口訣

> **口訣:** 邊依延遲升序排序後用 DSU 逐一合併 (Kruskal), 當連通分量降到 k 個時, 當前加入的那條邊權就是最小化後的最大延遲.

---

## Architecture & Mathematical Equivalence

The problem can be modeled from two symmetric viewpoints that yield identical optimal bounds:

```mermaid
flowchart TD
    subgraph TopDown["Top-Down View (Cutting Heavy Edges)"]
        MST["Compute Minimum Spanning Tree (MST)"] --> DropCycle["Drop cycle non-tree edges (zero partition impact)"]
        DropCycle --> CutEdges["Remove (k - 1) heaviest edges from MST"]
        LeavesK["Yields k trees (regions)"]
        LeavesK --> Bottleneck["Remaining max latency = (n - k)-th edge"]
    end
```

```mermaid
flowchart TD
    subgraph BottomUp["Bottom-Up View (Kruskal Greedy Contraction)"]
        StartSingles["Start with n isolated nodes (cost 0)"] --> SortEdges["Sort edges by latency ascending"]
        SortEdges --> UnionFind["Add edge into DSU if endpoints in different sets"]
        UnionFind --> CheckK{"Active components <= k?"}
        CheckK -- No --> UnionFind
        CheckK -- Yes --> StopGreedy["Current edge weight is optimal bottleneck"]
    end
```

### Algorithm Implementations Mapping

1. **Top-Down Spanning Forest Cut** (`MinimizeMaximumLatencyPrimMST` / `PrimMSTPartitioner`):
   Computes the Minimum Spanning Forest (MSF) with $C$ initial components via Prim's algorithm with a priority queue. To reach $\le k$ regions, removes the heaviest $k - C$ edges from the forest, leaving $n - k$ edges where the largest remaining edge latency is optimal.
2. **Bottom-Up Greedy Contraction** (`MinimizeMaximumComponentCost` / `KruskalGreedyPartitioner`):
   Sorts all candidate edges and greedily contracts components using Disjoint Set Union (DSU) until active components $\le k$.
3. **Threshold Binary Search with DSU** (`MinimizeMaximumLatencyBinarySearchDSU` / `BinarySearchDSUPartitioner`):
   Binary searches continuous latency interval $[0, \max W]$ using DSU connectivity counting.
4. **Threshold Binary Search with Graph Traversal** (`MinimizeMaximumLatencyBinarySearchBFS` / `BinarySearchBFSPartitioner`):
   Binary searches latency interval $[0, \max W]$ using pure BFS graph traversal without Disjoint Set allocations.
5. **Discrete Binary Search on Unique Edge Latencies** (`MinimizeMaximumLatencyDiscreteBinarySearch` / `DiscreteBinarySearchPartitioner`):
   Restricts the search range to the sorted unique edge latencies in the input, reducing binary search iterations to $\log_2(|E|)$.

### Why Kruskal's Greedy Stopping is Optimal

Let edges be ordered such that $w(e_1) \le w(e_2) \le \dots \le w(e_m)$.
Suppose adding edge $e^*$ with weight $W^*$ reduces the number of connected components from $k + 1$ to $k$.

1. **Lower Bound**: Prior to considering $e^*$, all edges with latency $< W^*$ were available. Using all edges with weight $< W^*$ still resulted in $> k$ components. Therefore, any subgraph with $\le k$ regions must include at least one edge with latency $\ge W^*$. The optimal answer is at least $W^*$.
2. **Upper Bound**: The greedy selection reaches $\le k$ regions using only edges with weight $\le W^*$. Thus, the maximum latency within any region is at most $W^*$.
3. **Conclusion**: The minimum possible maximum latency is exactly $W^*$.

---

## Major Differences Between Algorithms

The five solvers under this package attack the minimax latency problem with fundamentally different directions, search spaces, and connectivity subsystems:

### Detailed Comparison Matrix

| Dimension | Kruskal Greedy DSU | Prim MST + Heavy Cut | Binary Search (DSU) | Binary Search (BFS) | Discrete Binary Search |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Solver Struct** | `KruskalGreedyPartitioner` | `PrimMSTPartitioner` | `BinarySearchDSUPartitioner` | `BinarySearchBFSPartitioner` | `DiscreteBinarySearchPartitioner` |
| **Paradigm** | Bottom-up greedy contraction | Top-down tree pruning | Feasibility bisection | Feasibility bisection | Discrete key bisection |
| **Search Space** | Direct: sorted edge list | Direct: priority queue frontier | Continuous $[0, \max W]$ ($\approx 30$ steps) | Continuous $[0, \max W]$ ($\approx 30$ steps) | Discrete unique $W \in E$ ($\le \log_2 E$ steps) |
| **Connectivity Engine** | Incremental DSU (`UnionFind`) | Min-Heap priority queue | DSU rebuilt per iteration | Multi-source BFS traversal | DSU rebuilt per iteration |
| **Early Exit?** | **Yes**: halts immediately when components $\le k$ | **No**: must construct full MSF ($V - C$ edges) | **No**: completes all binary search steps | **No**: completes all binary search steps | **No**: completes all binary search steps |
| **Time Complexity** | $\mathcal{O}(E \log E + E \cdot \alpha(V))$ | $\mathcal{O}(E \log V + V \log V)$ | $\mathcal{O}(E \log(\max W) \cdot \alpha(V))$ | $\mathcal{O}((V + E) \log(\max W))$ | $\mathcal{O}(E \log E + E \log(\min(E, V)) \cdot \alpha(V))$ |
| **Sensitivity to $k$** | High: large $k$ finishes in few iterations | Low: builds complete MSF regardless of $k$ | None: binary search bounds unchanged | None: binary search bounds unchanged | None: binary search bounds unchanged |
| **Sensitivity to $\max W$** | None: depends only on edge count $E$ | None: depends only on $V$ and $E$ | High: $W \le 10^9 \to \approx 30$ iterations | High: $W \le 10^9 \to \approx 30$ iterations | None: bounded by unique edge count |
| **Memory Allocation** | Low: edge slice + DSU arrays | Medium: adjacency list + heap | Medium: repeated DSU resets | Low: adjacency list + reusable BFS queue/visited | Low: unique edge slice + DSU arrays |

### Key Algorithmic Trade-offs

1. **Bottom-Up Greedy (Kruskal) vs. Top-Down Pruning (Prim)**:
   - **Kruskal**: Begins at $V$ isolated nodes (cost 0) and contract edges incrementally. If $k$ is close to $V$, it reaches the quota after examining only a few light edges, achieving instant sub-millisecond exits.
   - **Prim**: Requires constructing the entire Minimum Spanning Forest ($V - C$ tree edges) first, and then picking the $(V - k)$-th tree edge. Its construction overhead is identical whether $k = 1$ or $k = V - 1$.
2. **Continuous vs. Discrete Binary Search**:
   - **Continuous BS**: Bisects the mathematical integer range $[0, 10^9]$, executing $\approx 30$ predicate evaluations even if the graph only contains 3 edges.
   - **Discrete BS**: First collects unique edge latencies ($|U| \le |E|$) and bisects over array indices. For a graph with 64 edges, it converges in at most 6 predicate evaluations.
3. **DSU vs. BFS for Feasibility Check**:
   - **DSU Predicate**: Fast edge filtration and union, but requires zeroing/reinitializing the parent array on each binary search step.
   - **BFS Predicate**: Operates directly on the adjacency list filtering out edges with weight $> \text{mid}$. No Disjoint Set data structure is allocated, and the visited boolean slice is reset linearly in cache-friendly memory.
4. **Why Kruskal Greedy is the Default Solution (`MinimizeMaximumComponentCost`)**:
   - Single-pass sorting $\mathcal{O}(E \log E)$ followed by a single sweep with early termination.
   - Completely avoids the constant-factor multiplier of outer binary search loops ($\times 30$).
   - Reaches exact bottleneck edge without boundary approximation.

---

## Worked Example: Step-by-Step State Walkthrough

Consider a 5-node network ($V=5$) with 6 candidate links:

- `(0, 1)` with latency `10`
- `(2, 3)` with latency `15`
- `(1, 3)` with latency `20`
- `(1, 2)` with latency `25`
- `(3, 4)` with latency `30`
- `(0, 4)` with latency `40`

### Step Trace Table

| Step | Candidate Edge | Latency | Endpoints in Same Component? |                      Action                      | Remaining Components | Max Latency So Far |
| :--: | :------------: | :-----: | :--------------------------: | :----------------------------------------------: | :------------------: | :----------------: |
| Init |       -        |    -    |              -               | 5 singleton components `{0}, {1}, {2}, {3}, {4}` |          5           |         0          |
|  1   |    `(0, 1)`    |   10    |              No              |   `Union(0, 1)` $\to$ `{0, 1}, {2}, {3}, {4}`    |          4           |         10         |
|  2   |    `(2, 3)`    |   15    |              No              |    `Union(2, 3)` $\to$ `{0, 1}, {2, 3}, {4}`     |          3           |         15         |
|  3   |    `(1, 3)`    |   20    |              No              |     `Union(1, 3)` $\to$ `{0, 1, 2, 3}, {4}`      |          2           |         20         |
|  4   |    `(1, 2)`    |   25    |       **Yes** (Cycle)        | Redundant link skipped $\to$ `{0, 1, 2, 3}, {4}` |          2           |         20         |
|  5   |    `(3, 4)`    |   30    |              No              |      `Union(3, 4)` $\to$ `{0, 1, 2, 3, 4}`       |          1           |         30         |
|  6   |    `(0, 4)`    |   40    |       **Yes** (Cycle)        |              Redundant link skipped              |          1           |         30         |

### Outcome Across Different Regional Quotas ($k$)

```mermaid
flowchart LR
    subgraph K5["k = 5 Regions"]
        direction TB
        N0["{0}"] ~~~ N1["{1}"] ~~~ N2["{2}"] ~~~ N3["{3}"] ~~~ N4["{4}"]
        L5["Max Latency = 0"]
    end
    subgraph K3["k = 3 Regions"]
        direction TB
        C3_1["{0, 1} (edge: 10)"]
        C3_2["{2, 3} (edge: 15)"]
        C3_3["{4} (isolated)"]
        L3["Max Latency = 15"]
    end
    subgraph K2["k = 2 Regions"]
        direction TB
        C2_1["{0, 1, 2, 3} (max edge: 20)"]
        C2_2["{4} (isolated)"]
        L2["Max Latency = 20"]
    end
    subgraph K1["k = 1 Region"]
        direction TB
        C1["{0, 1, 2, 3, 4} (max edge: 30)"]
        L1["Max Latency = 30"]
    end
```

- When $k = 5$: Initial components $= 5 \le 5$, cost is `0`.
- When $k = 3$: Halts after processing `(2, 3, 15)`. Cost is `15`.
- When $k = 2$: Halts after processing `(1, 3, 20)`. Cost is `20`.
- When $k = 1$: Halts after processing `(3, 4, 30)`. Cost is `30`.

---

## Edge Case Matrix

| Edge Case                     | Condition                      | Expected Return         | Rationale                                          |
| :---------------------------- | :----------------------------- | :---------------------- | :------------------------------------------------- |
| **Quota $\ge$ Node Count**    | $k \ge V$                      | `0`                     | Every node can remain a singleton; no edges needed |
| **Single Node**               | $V = 1, k \ge 1$               | `0`                     | Trivially 1 region with 0 edges                    |
| **Fully Connected ($k = 1$)** | $k = 1$                        | Max edge in MST         | Standard Minimax bottleneck spanning tree          |
| **Disconnected Input Graph**  | Total initial components $> k$ | `-1`                    | Cannot form $\le k$ regions even keeping all edges |
| **Identical Edge Latencies**  | All edges have weight $W$      | `W` (if $k < V$) or `0` | Tie-breaking does not alter component count        |

---

## Complexity Comparison

| Approach                                 | Time Complexity                                              | Space Complexity     | Practical Pros & Cons                                                                         |
| :--------------------------------------- | :----------------------------------------------------------- | :------------------- | :-------------------------------------------------------------------------------------------- |
| **Kruskal Greedy DSU**                   | $\mathcal{O}(E \log E + E \cdot \alpha(V))$                  | $\mathcal{O}(V + E)$ | **Optimal**: single-pass edge scan, stops immediately upon reaching $\le k$ components        |
| **Binary Search on Latency (DSU)**       | $\mathcal{O}(E \log(\max W) \cdot \alpha(V))$                | $\mathcal{O}(V + E)$ | Requires $\approx 30$ iterations for $W \le 10^9$; resets DSU each iteration                  |
| **Binary Search with BFS Traversal**     | $\mathcal{O}((V + E) \log(\max W))$                          | $\mathcal{O}(V + E)$ | Traverses graph directly without Union-Find; linear $\mathcal{O}(V + E)$ per feasibility check |
| **Top-Down Prim MST + Heavy Cut**        | $\mathcal{O}(E \log V + V \log V)$                           | $\mathcal{O}(V + E)$ | Priority queue builds Minimum Spanning Forest; drops heaviest $k - C$ edges to leave $k$ trees |
| **Discrete Binary Search (Unique Keys)** | $\mathcal{O}(E \log E + E \log(\min(E, V)) \cdot \alpha(V))$ | $\mathcal{O}(V + E)$ | Bounded search space to distinct latencies in input; skips empty latency search intervals      |
