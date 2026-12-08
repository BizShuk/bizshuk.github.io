"""Canonical definitions, explanations, and href mappings for Data Structures and Algorithms."""

from __future__ import annotations

DS_CATALOG: dict[str, dict] = {
    "Array / Slice": {
        "slug": "array-slice",
        "summary": "Contiguous indexed sequence supporting O(1) random access and cache-friendly linear scans.",
        "complexity": "Access O(1), Append O(1) amortized, Insert/Delete O(N)",
        "when": "Fixed/dynamic sequences, in-place indexing, prefix/suffix scans, and DP tables.",
        "files": [],
    },
    "Hash Map / Set": {
        "slug": "hash-map-set",
        "summary": "Key-value associative table or membership set using hashing for average O(1) lookup and insert.",
        "complexity": "Lookup/Insert/Delete O(1) avg, Space O(N)",
        "when": "Complement lookups, frequency counting, deduplication, visited tracking, and grouping.",
        "files": [],
    },
    "String": {
        "slug": "string",
        "summary": "Immutable/mutable character sequence for pattern matching, parsing, palindromes, and encoding.",
        "complexity": "Index O(1), Concat/Slice O(N)",
        "when": "Substrings, anagrams, parentheses validation, path normalization, and palindrome checks.",
        "files": [],
    },
    "Stack": {
        "slug": "stack",
        "summary": "LIFO container (and monotonic stack variant) for nested structure matching and nearest-greater/smaller queries.",
        "complexity": "Push/Pop/Peek O(1), Space O(N)",
        "when": "Parentheses matching, expression/path parsing, collision resolution, and monotonic spans.",
        "files": ["monotonic_stack.go"],
    },
    "Queue / Deque": {
        "slug": "queue-deque",
        "summary": "FIFO queue and double-ended monotonic deque for level-order traversal and sliding-window extrema.",
        "complexity": "Enqueue/Dequeue O(1), Space O(N)",
        "when": "BFS frontiers, task cooldown scheduling, and O(N) sliding window maximum/minimum.",
        "files": ["monotonic_queue.go"],
    },
    "Heap / Priority Queue": {
        "slug": "heap-priority-queue",
        "summary": "Binary heap maintaining min or max element at the root for O(log N) insert/extract and O(1) peek.",
        "complexity": "Push/Pop O(log N), Peek O(1), Heapify O(N)",
        "when": "Top-K, running median (dual heap), greedy resource reservation, and Dijkstra/Prim.",
        "files": ["priority_queue.go", "min_heap.go", "max_heap.go"],
    },
    "Linked List": {
        "slug": "linked-list",
        "summary": "Pointer-linked nodes (singly or doubly linked) enabling O(1) splice/unlink given a node reference.",
        "complexity": "Insert/Delete at node O(1), Search O(N)",
        "when": "LRU Cache (with HashMap), cycle detection, list merging, and in-place pointer rewiring.",
        "files": ["list_node.go", "doubly_linked_list.go"],
    },
    "Binary Tree / BST": {
        "slug": "binary-tree-bst",
        "summary": "Hierarchical node structure where each node has up to two children; BST enforces left < root < right.",
        "complexity": "Traversal O(N), Balanced BST Search/Insert O(log N)",
        "when": "Tree DP, LCA queries, level-order/depth scans, BST validation, and serialization.",
        "files": ["tree_node.go", "tree_lca.go"],
    },
    "Trie": {
        "slug": "trie",
        "summary": "Prefix tree (character or bitwise binary trie) sharing common prefixes across keys.",
        "complexity": "Insert/Search O(L) where L is key length / bit width",
        "when": "Prefix autocomplete, word/BIN routing, and maximum XOR pair queries (BinaryTrie).",
        "files": ["trie.go", "binary_trie.go"],
    },
    "Union-Find (DSU)": {
        "slug": "union-find",
        "summary": "Disjoint-set forest with path compression and union by rank for near-constant connectivity queries.",
        "complexity": "Find/Union O(α(N)) ≈ O(1) amortized, Space O(N)",
        "when": "Dynamic connected components, cycle detection, Kruskal MST, and equivalence grouping.",
        "files": ["union_find.go"],
    },
    "Graph": {
        "slug": "graph",
        "summary": "Vertices and edges (directed/undirected, weighted/unweighted) modeling networks and dependencies.",
        "complexity": "Adjacency List Space O(V + E)",
        "when": "Reachability, shortest paths, dependency scheduling (DAG), SCCs, and network flow.",
        "files": [],
    },
    "Matrix / Grid": {
        "slug": "matrix-grid",
        "summary": "2D array representing spatial grids, boards, or DP state tables with 4/8-directional neighbors.",
        "complexity": "Space O(R × C), Full scan O(R × C)",
        "when": "Flood fill, multi-source grid BFS, 2D DP, and robot/simulation movement.",
        "files": [],
    },
    "Interval": {
        "slug": "interval",
        "summary": "Closed/half-open [start, end] ranges typically processed by sorting endpoints and sweeping.",
        "complexity": "Sort + Sweep O(N log N)",
        "when": "Merging overlapping intervals, scheduling, and sweep-line event counting.",
        "files": [],
    },
    "Bitmask": {
        "slug": "bitmask",
        "summary": "Integer bit-vectors representing subsets, states, or parity flags with O(1) bitwise transitions.",
        "complexity": "State space O(2^N), Transition O(1)",
        "when": "Subset DP (TSP/assignment), XOR properties, and compact state compression.",
        "files": [],
    },
    "Range & Probabilistic": {
        "slug": "range-probabilistic",
        "summary": "Specialized structures in pkg/data_structure for range queries, ordered skip lists, and membership tests.",
        "complexity": "Fenwick/Segment O(log N), Sparse Table O(1) query, Bloom Filter O(k)",
        "when": "Range sum/min queries, dynamic prefix updates, and space-efficient membership checks.",
        "files": ["fenwick_tree.go", "segment_tree.go", "sparse_table.go", "skip_list.go", "bloom_filter.go"],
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
        "slug": "greedy",
        "summary": "Locally optimal choice at each step backed by an exchange argument or monotonic invariant.",
    },
    "Kadane": {
        "slug": "kadane",
        "summary": "Single-pass DP/greedy scan tracking the best subarray ending at the current index in O(N) / O(1).",
    },
    "Math / Number Theory": {
        "slug": "math-number-theory",
        "summary": "GCD, prime sieves, modular arithmetic, divisor factorization, and parity invariants.",
    },
    "Simulation": {
        "slug": "simulation",
        "summary": "Step-by-step state machine or coordinate/heading simulation following problem rules.",
    },
    "Design": {
        "slug": "design",
        "summary": "Composing multiple data structures (e.g. HashMap + DoublyLinkedList, Dual Heap) to meet strict O(1)/O(log N) APIs.",
    },
    "Linear Scan": {
        "slug": "linear-scan",
        "summary": "Single or few O(N) passes maintaining running state, counters, or in-place index placement.",
    },
}


def get_ds_href(ds_name: str, base_prefix: str) -> str:
    slug = DS_CATALOG[ds_name]["slug"]
    return f"{base_prefix}pkg/data_structure/index.html#{slug}"


def get_algo_href(algo_name: str, base_prefix: str) -> str:
    for domain, info in ALGO_DOMAIN_CATALOG.items():
        if algo_name in info["algos"]:
            slug = info["algos"][algo_name]["slug"]
            return f"{base_prefix}pkg/algo/{domain}/index.html#{slug}"
    if algo_name in GENERAL_ALGOS:
        slug = GENERAL_ALGOS[algo_name]["slug"]
        return f"{base_prefix}pkg/algo/index.html#{slug}"
    return f"{base_prefix}pkg/algo/index.html"
