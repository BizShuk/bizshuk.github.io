"""Canonical definitions, explanations, and href mappings for Data Structures and Algorithms."""

from __future__ import annotations

DS_CATALOG: dict[str, dict] = {
    "Array / Slice": {
        "folder": "array_slice",
        "summary": "Contiguous indexed sequence supporting O(1) random access and cache-friendly linear scans.",
        "complexity": "Access O(1), Append O(1) amortized, Insert/Delete O(N)",
        "when": "Fixed/dynamic sequences, in-place indexing, prefix/suffix scans, and DP tables.",
    },
    "Hash Map / Set": {
        "folder": "hash_map_set",
        "summary": "Key-value associative table or membership set using hashing for average O(1) lookup and insert.",
        "complexity": "Lookup/Insert/Delete O(1) avg, Space O(N)",
        "when": "Complement lookups, frequency counting, deduplication, visited tracking, and grouping.",
    },
    "String": {
        "folder": "string",
        "summary": "Immutable/mutable character sequence for pattern matching, parsing, palindromes, and encoding.",
        "complexity": "Index O(1), Concat/Slice O(N)",
        "when": "Substrings, anagrams, parentheses validation, path normalization, and palindrome checks.",
    },
    "Stack": {
        "folder": "stack",
        "summary": "LIFO container (and monotonic stack variant) for nested structure matching and nearest-greater/smaller queries.",
        "complexity": "Push/Pop/Peek O(1), Space O(N)",
        "when": "Parentheses matching, expression/path parsing, collision resolution, and monotonic spans.",
    },
    "Queue / Deque": {
        "folder": "queue",
        "summary": "FIFO queue and double-ended monotonic deque for level-order traversal and sliding-window extrema.",
        "complexity": "Enqueue/Dequeue O(1), Space O(N)",
        "when": "BFS frontiers, task cooldown scheduling, and O(N) sliding window maximum/minimum.",
    },
    "Heap / Priority Queue": {
        "folder": "heap",
        "summary": "Binary heap maintaining min or max element at the root for O(log N) insert/extract and O(1) peek.",
        "complexity": "Push/Pop O(log N), Peek O(1), Heapify O(N)",
        "when": "Top-K, running median (dual heap), greedy resource reservation, and Dijkstra/Prim.",
    },
    "Linked List": {
        "folder": "linked_list",
        "summary": "Pointer-linked nodes (singly or doubly linked) enabling O(1) splice/unlink given a node reference.",
        "complexity": "Insert/Delete at node O(1), Search O(N)",
        "when": "LRU Cache (with HashMap), cycle detection, list merging, and in-place pointer rewiring.",
    },
    "Binary Tree / BST": {
        "folder": "binary_tree",
        "summary": "Hierarchical node structure where each node has up to two children; BST enforces left < root < right.",
        "complexity": "Traversal O(N), Balanced BST Search/Insert O(log N)",
        "when": "Tree DP, LCA queries, level-order/depth scans, BST validation, and serialization.",
    },
    "Trie": {
        "folder": "trie",
        "summary": "Prefix tree (character or bitwise binary trie) sharing common prefixes across keys.",
        "complexity": "Insert/Search O(L) where L is key length / bit width",
        "when": "Prefix autocomplete, word/BIN routing, and maximum XOR pair queries (BinaryTrie).",
    },
    "Union-Find (DSU)": {
        "folder": "union_find",
        "summary": "Disjoint-set forest with path compression and union by rank for near-constant connectivity queries.",
        "complexity": "Find/Union O(α(N)) ≈ O(1) amortized, Space O(N)",
        "when": "Dynamic connected components, cycle detection, Kruskal MST, and equivalence grouping.",
    },
    "Graph": {
        "folder": "graph",
        "summary": "Vertices and edges (directed/undirected, weighted/unweighted) modeling networks and dependencies.",
        "complexity": "Adjacency List Space O(V + E)",
        "when": "Reachability, shortest paths, dependency scheduling (DAG), SCCs, and network flow.",
    },
    "Matrix / Grid": {
        "folder": "matrix_grid",
        "summary": "2D array representing spatial grids, boards, or DP state tables with 4/8-directional neighbors.",
        "complexity": "Space O(R × C), Full scan O(R × C)",
        "when": "Flood fill, multi-source grid BFS, 2D DP, and robot/simulation movement.",
    },
    "Interval": {
        "folder": "interval",
        "summary": "Closed/half-open [start, end] ranges typically processed by sorting endpoints and sweeping.",
        "complexity": "Sort + Sweep O(N log N)",
        "when": "Merging overlapping intervals, scheduling, and sweep-line event counting.",
    },
    "Bitmask": {
        "folder": "bitmask",
        "summary": "Integer bit-vectors representing subsets, states, or parity flags with O(1) bitwise transitions.",
        "complexity": "State space O(2^N), Transition O(1)",
        "when": "Subset DP (TSP/assignment), XOR properties, and compact state compression.",
    },
    "Fenwick Tree": {
        "folder": "fenwick_tree",
        "summary": "Binary Indexed Tree supporting prefix sum queries and point updates in O(log N) with minimal memory.",
        "complexity": "Update/Query O(log N), Space O(N)",
        "when": "Dynamic prefix sums, inversion counting, and frequency queries.",
    },
    "Segment Tree": {
        "folder": "segment_tree",
        "summary": "Binary tree over array intervals supporting arbitrary associative range queries and point/range updates.",
        "complexity": "Build O(N), Query/Update O(log N), Space O(4N)",
        "when": "Range min/max/sum queries with dynamic updates.",
    },
    "Sparse Table": {
        "folder": "sparse_table",
        "summary": "Precomputed power-of-two jump table for static idempotent range queries (RMQ) in O(1).",
        "complexity": "Build O(N log N), Query O(1), Space O(N log N)",
        "when": "Static range minimum/maximum/GCD queries without updates.",
    },
    "Skip List": {
        "folder": "skip_list",
        "summary": "Probabilistic multi-level linked list providing balanced-tree-like O(log N) search, insert, and delete.",
        "complexity": "Search/Insert/Delete O(log N) expected, Space O(N)",
        "when": "Ordered key-value maps and concurrent-friendly sorted indexes.",
    },
    "Bloom Filter": {
        "folder": "bloom_filter",
        "summary": "Space-efficient probabilistic bit-array for fast set membership testing with zero false negatives.",
        "complexity": "Insert/Query O(k) hash probes, Space O(m bits)",
        "when": "Pre-filtering cache/disk lookups and streaming deduplication.",
    },
}

ALGO_DOMAIN_CATALOG: dict[str, dict] = {
    "backtrack": {
        "title": "Backtracking",
        "summary": "Incremental candidate construction with pruning and state rollback to explore combinations, permutations, and subsets.",
        "complexity": "Exponential in branching factor (e.g. O(N!), O(2^N))",
        "algos": {
            "Backtracking": {
                "slug": "backtracking",
                "summary": "Choose -> Explore -> Unchoose DFS over decision trees with early pruning.",
            }
        },
    },
    "dp": {
        "title": "Dynamic Programming",
        "summary": "Optimal substructure + overlapping subproblems solved via memoization or bottom-up tabulation with rolling space compression.",
        "complexity": "O(States × Transitions), often space-compressed to O(1) or O(N)",
        "algos": {
            "Dynamic Programming": {
                "slug": "dynamic-programming",
                "summary": "0/1 & unbounded knapsack, LCS, LIS, and state-transition tabulation.",
            }
        },
    },
    "graph": {
        "title": "Graph Algorithms",
        "summary": "Traversal, topological ordering, shortest paths, minimum spanning trees/forests, strongly connected components, and max flow.",
        "complexity": "O(V + E) for BFS/DFS/Kahn/Tarjan; O(E log V) for Dijkstra/Prim/Kruskal",
        "algos": {
            "BFS": {"slug": "bfs", "summary": "Queue-based level-order traversal for unweighted shortest paths and multi-source expansion."},
            "DFS": {"slug": "dfs", "summary": "Recursive/stack traversal for connectivity, flood fill, cycle detection, and tree post/in-order."},
            "Topological Sort": {"slug": "topological-sort", "summary": "Kahn's in-degree queue ordering for DAG dependency resolution and cycle detection."},
            "Shortest Path": {"slug": "shortest-path", "summary": "Dijkstra (non-negative weights), Bellman-Ford (K-stop / negative edges), Floyd-Warshall."},
            "MST": {"slug": "mst", "summary": "Kruskal, Prim, and Borůvka for minimum spanning trees/forests and bottleneck edges."},
            "Max Flow": {"slug": "max-flow", "summary": "Edmonds-Karp augmenting path BFS for maximum s-t network flow."},
            "SCC": {"slug": "scc", "summary": "Tarjan's single-pass DFS low-link algorithm for strongly connected components."},
        },
    },
    "prefix": {
        "title": "Prefix Sum & Difference Array",
        "summary": "Precomputed cumulative sums for O(1) range queries and difference arrays for O(1) range updates.",
        "complexity": "Build O(N), Query/Update O(1)",
        "algos": {
            "Prefix Sum / Diff Array": {
                "slug": "prefix-sum-diff-array",
                "summary": "Running prefix sums (often paired with HashMap) and difference arrays for range updates.",
            }
        },
    },
    "search": {
        "title": "Search & Selection",
        "summary": "Logarithmic binary search on sorted arrays or monotonic answer spaces, plus QuickSelect for O(N) average K-th element.",
        "complexity": "Binary Search O(log N), QuickSelect O(N) avg",
        "algos": {
            "Binary Search": {
                "slug": "binary-search",
                "summary": "Halving search intervals on sorted/rotated arrays or monotonic feasibility predicates.",
            }
        },
    },
    "sort": {
        "title": "Sorting & Divide and Conquer",
        "summary": "Comparison sorts (MergeSort, QuickSort, HeapSort) and divide-and-conquer inversion counting.",
        "complexity": "O(N log N) time",
        "algos": {
            "Sorting": {"slug": "sorting", "summary": "Ordering elements or intervals to enable greedy sweeps and two-pointer scans."},
            "Divide & Conquer": {"slug": "divide-conquer", "summary": "Splitting into independent subproblems and merging results (e.g. inversion count)."},
        },
    },
    "stringalgo": {
        "title": "String Algorithms",
        "summary": "Linear-time pattern matching and palindrome algorithms: KMP, Z-algorithm, Rabin-Karp, Aho-Corasick, and Manacher.",
        "complexity": "O(N + M) for KMP/Z/Manacher",
        "algos": {},
    },
    "twopointers": {
        "title": "Two Pointers & Sliding Window",
        "summary": "Coordinated index pairs (converging, fast/slow, or variable-width window) avoiding O(N²) nested scans.",
        "complexity": "O(N) time, O(1) or O(K) space",
        "algos": {
            "Two Pointers": {"slug": "two-pointers", "summary": "Left/right converging pointers, fast/slow cycle pointers, or center expansion."},
            "Sliding Window": {"slug": "sliding-window", "summary": "Expandable/shrinkable window maintaining frequency or sum invariants in O(N)."},
        },
    },
}

GENERAL_ALGOS: dict[str, dict] = {
    "Greedy": {
        "folder": "greedy",
        "summary": "Locally optimal choice at each step backed by an exchange argument or monotonic invariant.",
    },
    "Kadane": {
        "folder": "kadane",
        "summary": "Single-pass DP/greedy scan tracking the best subarray ending at the current index in O(N) / O(1).",
    },
    "Math / Number Theory": {
        "folder": "math_number_theory",
        "summary": "GCD, prime sieves, modular arithmetic, divisor factorization, and parity invariants.",
    },
    "Simulation": {
        "folder": "simulation",
        "summary": "Step-by-step state machine or coordinate/heading simulation following problem rules.",
    },
    "Design": {
        "folder": "design",
        "summary": "Composing multiple data structures (e.g. HashMap + DoublyLinkedList, Dual Heap) to meet strict O(1)/O(log N) APIs.",
    },
    "Linear Scan": {
        "folder": "linear_scan",
        "summary": "Single or few O(N) passes maintaining running state, counters, or in-place index placement.",
    },
}


def get_ds_href(ds_name: str, base_prefix: str) -> str:
    folder = DS_CATALOG[ds_name]["folder"]
    return f"{base_prefix}pkg/data_structure/{folder}/index.html"


def get_algo_href(algo_name: str, base_prefix: str) -> str:
    for domain, info in ALGO_DOMAIN_CATALOG.items():
        if algo_name in info["algos"]:
            slug = info["algos"][algo_name]["slug"]
            return f"{base_prefix}pkg/algo/{domain}/index.html#{slug}"
    if algo_name in GENERAL_ALGOS:
        folder = GENERAL_ALGOS[algo_name]["folder"]
        return f"{base_prefix}pkg/algo/{folder}/index.html"
    return f"{base_prefix}pkg/algo/index.html"
