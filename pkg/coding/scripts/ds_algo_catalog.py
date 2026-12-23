"""Canonical definitions, explanations, and href mappings for Data Structures and Algorithms."""

from __future__ import annotations

DS_CATALOG: dict[str, dict] = {
    "Array / Slice": {
        "folder": "array_slice",
        "title_zh": "陣列 / 切片 (Array / Slice)",
        "summary": "Contiguous indexed sequence supporting O(1) random access and cache-friendly linear scans.",
        "summary_zh": "連續記憶體索引序列, 支援 O(1) 隨機存取與對快取友善的線性掃描.",
        "complexity": "Access O(1), Append O(1) amortized, Insert/Delete O(N)",
        "complexity_zh": "存取 O(1), 尾端新增均攤 O(1), 插入/刪除 O(N)",
        "when": "Fixed/dynamic sequences, in-place indexing, prefix/suffix scans, and DP tables.",
        "when_zh": "固定/動態序列, 原地索引操作, 前綴/後綴掃描與 DP 表格.",
    },
    "Hash Map / Set": {
        "folder": "hash_map_set",
        "title_zh": "雜湊表 / 集合 (Hash Map / Set)",
        "summary": "Key-value associative table or membership set using hashing for average O(1) lookup and insert.",
        "summary_zh": "透過雜湊函式實作鍵值對映射或成員集合, 平均 O(1) 查詢與新增.",
        "complexity": "Lookup/Insert/Delete O(1) avg, Space O(N)",
        "complexity_zh": "查詢/新增/刪除平均 O(1), 空間 O(N)",
        "when": "Complement lookups, frequency counting, deduplication, visited tracking, and grouping.",
        "when_zh": "補數查詢, 頻率統計, 去重, 走訪標記與分組.",
    },
    "String": {
        "folder": "string",
        "title_zh": "字串 (String)",
        "summary": "Immutable/mutable character sequence for pattern matching, parsing, palindromes, and encoding.",
        "summary_zh": "不可變/可變字元序列, 用於模式比對, 解析, 迴文判斷與編碼.",
        "complexity": "Index O(1), Concat/Slice O(N)",
        "complexity_zh": "索引 O(1), 串接/切片 O(N)",
        "when": "Substrings, anagrams, parentheses validation, path normalization, and palindrome checks.",
        "when_zh": "子字串, 異位詞, 括號合法性驗證, 路徑正規化與迴文檢查.",
    },
    "Stack": {
        "folder": "stack",
        "title_zh": "堆疊 (Stack)",
        "summary": "LIFO container (and monotonic stack variant) for nested structure matching and nearest-greater/smaller queries.",
        "summary_zh": "後進先出 (LIFO) 容器與單調堆疊變體, 用於巢狀結構配對與最近更大/更小值查詢.",
        "complexity": "Push/Pop/Peek O(1), Space O(N)",
        "complexity_zh": "推入/彈出/查看頂端 O(1), 空間 O(N)",
        "when": "Parentheses matching, expression/path parsing, collision resolution, and monotonic spans.",
        "when_zh": "括號配對, 運算式/路徑解析, 碰撞消除與單調區間.",
    },
    "Queue / Deque": {
        "folder": "queue",
        "title_zh": "佇列 / 雙端佇列 (Queue / Deque)",
        "summary": "FIFO queue and double-ended monotonic deque for level-order traversal and sliding-window extrema.",
        "summary_zh": "先進先出 (FIFO) 佇列與單調雙端佇列, 用於層序走訪與滑動視窗極值.",
        "complexity": "Enqueue/Dequeue O(1), Space O(N)",
        "complexity_zh": "入隊/出隊 O(1), 空間 O(N)",
        "when": "BFS frontiers, task cooldown scheduling, and O(N) sliding window maximum/minimum.",
        "when_zh": "BFS 擴散邊界, 任務冷卻排程與 O(N) 滑動視窗最大/最小值.",
    },
    "Heap / Priority Queue": {
        "folder": "heap",
        "title_zh": "堆積 / 優先佇列 (Heap / Priority Queue)",
        "summary": "Binary heap maintaining min or max element at the root for O(log N) insert/extract and O(1) peek.",
        "summary_zh": "以二元堆積維護根節點最小或最大值, 支援 O(log N) 插入/取出與 O(1) 查詢頂端.",
        "complexity": "Push/Pop O(log N), Peek O(1), Heapify O(N)",
        "complexity_zh": "推入/彈出 O(log N), 查看頂端 O(1), 建堆 O(N)",
        "when": "Top-K, running median (dual heap), greedy resource reservation, and Dijkstra/Prim.",
        "when_zh": "Top-K, 串流中位數 (雙堆), 貪婪資源配置與 Dijkstra/Prim.",
    },
    "Linked List": {
        "folder": "linked_list",
        "title_zh": "鏈結串列 (Linked List)",
        "summary": "Pointer-linked nodes (singly or doubly linked) enabling O(1) splice/unlink given a node reference.",
        "summary_zh": "指標串接節點 (單向或雙向), 持有節點指標時可 O(1) 插入或移除.",
        "complexity": "Insert/Delete at node O(1), Search O(N)",
        "complexity_zh": "指定節點插入/刪除 O(1), 搜尋 O(N)",
        "when": "LRU Cache (with HashMap), cycle detection, list merging, and in-place pointer rewiring.",
        "when_zh": "LRU Cache (搭配 HashMap), 環偵測, 串列合併與原地指標反轉重接.",
    },
    "Binary Tree / BST": {
        "folder": "binary_tree",
        "title_zh": "二元樹 / 二元搜尋樹 (Binary Tree / BST)",
        "summary": "Hierarchical node structure where each node has up to two children; BST enforces left < root < right.",
        "summary_zh": "階層式節點結構, 每個節點最多兩個子節點; BST 滿足左子樹 < 根 < 右子樹.",
        "complexity": "Traversal O(N), Balanced BST Search/Insert O(log N)",
        "complexity_zh": "走訪 O(N), 平衡 BST 搜尋/插入 O(log N)",
        "when": "Tree DP, LCA queries, level-order/depth scans, BST validation, and serialization.",
        "when_zh": "樹形 DP, 最近共同祖先 (LCA), 層序/深度走訪, BST 驗證與序列化.",
    },
    "Trie": {
        "folder": "trie",
        "title_zh": "前綴樹 (Trie)",
        "summary": "Prefix tree (character or bitwise binary trie) sharing common prefixes across keys.",
        "summary_zh": "字元或二元位元前綴樹, 在多個鍵之間共享共同前綴.",
        "complexity": "Insert/Search O(L) where L is key length / bit width",
        "complexity_zh": "插入/搜尋 O(L), L 為鍵長或位元寬度",
        "when": "Prefix autocomplete, word/BIN routing, and maximum XOR pair queries (BinaryTrie).",
        "when_zh": "前綴自動補全, 字典/前綴路由與最大 XOR 配對查詢 (BinaryTrie).",
    },
    "Union-Find (DSU)": {
        "folder": "union_find",
        "title_zh": "並查集 (Union-Find / DSU)",
        "summary": "Disjoint-set forest with path compression and union by rank for near-constant connectivity queries.",
        "summary_zh": "結合路徑壓縮與按秩合併的不相交集合森林, 近似常數時間查詢連通性.",
        "complexity": "Find/Union O(α(N)) ≈ O(1) amortized, Space O(N)",
        "complexity_zh": "查詢/合併均攤 O(α(N)) ≈ O(1), 空間 O(N)",
        "when": "Dynamic connected components, cycle detection, Kruskal MST, and equivalence grouping.",
        "when_zh": "動態連通分量, 環偵測, Kruskal MST 與等價群組合併.",
    },
    "Graph": {
        "folder": "graph",
        "title_zh": "圖 (Graph)",
        "summary": "Vertices and edges (directed/undirected, weighted/unweighted) modeling networks and dependencies.",
        "summary_zh": "由頂點與邊 (有向/無向, 加權/無權) 組成, 用於建模網路與依賴關係.",
        "complexity": "Adjacency List Space O(V + E)",
        "complexity_zh": "鄰接串列空間 O(V + E)",
        "when": "Reachability, shortest paths, dependency scheduling (DAG), SCCs, and network flow.",
        "when_zh": "可達性, 最短路徑, 依賴排程 (DAG), 強連通分量 (SCC) 與最大流.",
    },
    "Matrix / Grid": {
        "folder": "matrix_grid",
        "title_zh": "矩陣 / 網格 (Matrix / Grid)",
        "summary": "2D array representing spatial grids, boards, or DP state tables with 4/8-directional neighbors.",
        "summary_zh": "二維陣列表示空間網格, 棋盤或 DP 狀態表, 支援四向/八向鄰居擴散.",
        "complexity": "Space O(R × C), Full scan O(R × C)",
        "complexity_zh": "空間 O(R × C), 全掃描 O(R × C)",
        "when": "Flood fill, multi-source grid BFS, 2D DP, and robot/simulation movement.",
        "when_zh": "淹水填充 (Flood Fill), 多源網格 BFS, 二維 DP 與模擬移動.",
    },
    "Interval": {
        "folder": "interval",
        "title_zh": "區間 (Interval)",
        "summary": "Closed/half-open [start, end] ranges typically processed by sorting endpoints and sweeping.",
        "summary_zh": "閉區間或半開區間 [start, end], 通常透過端點排序與掃描線處理.",
        "complexity": "Sort + Sweep O(N log N)",
        "complexity_zh": "排序 + 掃描線 O(N log N)",
        "when": "Merging overlapping intervals, scheduling, and sweep-line event counting.",
        "when_zh": "合併重疊區間, 排程與掃描線事件統計.",
    },
    "Bitmask": {
        "folder": "bitmask",
        "title_zh": "位元遮罩 (Bitmask)",
        "summary": "Integer bit-vectors representing subsets, states, or parity flags with O(1) bitwise transitions.",
        "summary_zh": "以整數位元向量表示子集合, 狀態或奇偶旗標, 透過位元運算 O(1) 轉移.",
        "complexity": "State space O(2^N), Transition O(1)",
        "complexity_zh": "狀態空間 O(2^N), 轉移 O(1)",
        "when": "Subset DP (TSP/assignment), XOR properties, and compact state compression.",
        "when_zh": "子集合狀態壓縮 DP (TSP/指派), XOR 性質與緊湊狀態編碼.",
    },
    "Fenwick Tree": {
        "folder": "fenwick_tree",
        "title_zh": "樹狀陣列 (Fenwick Tree / BIT)",
        "summary": "Binary Indexed Tree supporting prefix sum queries and point updates in O(log N) with minimal memory.",
        "summary_zh": "二元索引樹, 以極小記憶體支援 O(log N) 前綴和查詢與單點更新.",
        "complexity": "Update/Query O(log N), Space O(N)",
        "complexity_zh": "更新/查詢 O(log N), 空間 O(N)",
        "when": "Dynamic prefix sums, inversion counting, and frequency queries.",
        "when_zh": "動態前綴和, 逆序對計數與頻率查詢.",
    },
    "Segment Tree": {
        "folder": "segment_tree",
        "title_zh": "線段樹 (Segment Tree)",
        "summary": "Binary tree over array intervals supporting arbitrary associative range queries and point/range updates.",
        "summary_zh": "覆蓋陣列區間的二元樹, 支援任意具結合律的區間查詢與單點/區間更新.",
        "complexity": "Build O(N), Query/Update O(log N), Space O(4N)",
        "complexity_zh": "建樹 O(N), 查詢/更新 O(log N), 空間 O(4N)",
        "when": "Range min/max/sum queries with dynamic updates.",
        "when_zh": "含動態更新的區間最小/最大/總和查詢.",
    },
    "Sparse Table": {
        "folder": "sparse_table",
        "title_zh": "稀疏表 (Sparse Table)",
        "summary": "Precomputed power-of-two jump table for static idempotent range queries (RMQ) in O(1).",
        "summary_zh": "預計算 2 的次方跳躍表, 支援靜態冪等區間查詢 (如 RMQ) O(1) 回覆.",
        "complexity": "Build O(N log N), Query O(1), Space O(N log N)",
        "complexity_zh": "建表 O(N log N), 查詢 O(1), 空間 O(N log N)",
        "when": "Static range minimum/maximum/GCD queries without updates.",
        "when_zh": "無更新的靜態區間最小/最大/GCD 查詢.",
    },
    "Skip List": {
        "folder": "skip_list",
        "title_zh": "跳表 (Skip List)",
        "summary": "Probabilistic multi-level linked list providing balanced-tree-like O(log N) search, insert, and delete.",
        "summary_zh": "機率性多層鏈結串列, 提供近似平衡樹的 O(log N) 搜尋, 插入與刪除.",
        "complexity": "Search/Insert/Delete O(log N) expected, Space O(N)",
        "complexity_zh": "搜尋/插入/刪除期望 O(log N), 空間 O(N)",
        "when": "Ordered key-value maps and concurrent-friendly sorted indexes.",
        "when_zh": "有序鍵值映射與適合並發的排序索引.",
    },
    "Bloom Filter": {
        "folder": "bloom_filter",
        "title_zh": "布隆過濾器 (Bloom Filter)",
        "summary": "Space-efficient probabilistic bit-array for fast set membership testing with zero false negatives.",
        "summary_zh": "省空間的機率性位元陣列, 快速判斷元素是否可能存在且保證零偽陰性.",
        "complexity": "Insert/Query O(k) hash probes, Space O(m bits)",
        "complexity_zh": "插入/查詢 O(k) 次雜湊, 空間 O(m bits)",
        "when": "Pre-filtering cache/disk lookups and streaming deduplication.",
        "when_zh": "快取/磁碟查詢前置過濾與串流去重.",
    },
}

ALGO_DOMAIN_CATALOG: dict[str, dict] = {
    "backtrack": {
        "title": "Backtracking",
        "title_zh": "回溯法 (Backtracking)",
        "summary": "Incremental candidate construction with pruning and state rollback to explore combinations, permutations, and subsets.",
        "summary_zh": "透過漸進式建構候選解, 剪枝與狀態回復, 枚舉組合, 排列與子集合.",
        "complexity": "Exponential in branching factor (e.g. O(N!), O(2^N))",
        "complexity_zh": "隨分支數呈指數級成長 (如 O(N!), O(2^N))",
        "algos": {
            "Backtracking": {
                "slug": "backtracking",
                "title_zh": "回溯法 (Backtracking)",
                "summary": "Choose -> Explore -> Unchoose DFS over decision trees with early pruning.",
                "summary_zh": "在決策樹上執行「選擇 -> 遞迴探索 -> 撤銷選擇」的 DFS, 並提早剪枝.",
            }
        },
    },
    "dp": {
        "title": "Dynamic Programming",
        "title_zh": "動態規劃 (Dynamic Programming)",
        "summary": "Optimal substructure + overlapping subproblems solved via memoization or bottom-up tabulation with rolling space compression.",
        "summary_zh": "利用最佳子結構與重疊子問題, 透過記憶化遞迴或自底向上填表並搭配滾動空間壓縮.",
        "complexity": "O(States × Transitions), often space-compressed to O(1) or O(N)",
        "complexity_zh": "時間 O(狀態數 × 轉移數), 空間常可壓縮至 O(1) 或 O(N)",
        "algos": {
            "Dynamic Programming": {
                "slug": "dynamic-programming",
                "title_zh": "動態規劃 (Dynamic Programming)",
                "summary": "0/1 & unbounded knapsack, LCS, LIS, and state-transition tabulation.",
                "summary_zh": "0/1 與完全背包, LCS, LIS 以及狀態轉移填表.",
            }
        },
    },
    "graph": {
        "title": "Graph Algorithms",
        "title_zh": "圖演算法 (Graph Algorithms)",
        "summary": "Traversal, topological ordering, shortest paths, minimum spanning trees/forests, strongly connected components, and max flow.",
        "summary_zh": "涵蓋走訪, 拓撲排序, 最短路徑, 最小生成樹/森林, 強連通分量與最大流.",
        "complexity": "O(V + E) for BFS/DFS/Kahn/Tarjan; O(E log V) for Dijkstra/Prim/Kruskal",
        "complexity_zh": "BFS/DFS/Kahn/Tarjan 為 O(V + E); Dijkstra/Prim/Kruskal 為 O(E log V)",
        "algos": {
            "BFS": {
                "slug": "bfs",
                "title_zh": "廣度優先搜尋 (BFS)",
                "summary": "Queue-based level-order traversal for unweighted shortest paths and multi-source expansion.",
                "summary_zh": "以佇列進行層序走訪, 適用無權最短路徑與多源擴散.",
            },
            "DFS": {
                "slug": "dfs",
                "title_zh": "深度優先搜尋 (DFS)",
                "summary": "Recursive/stack traversal for connectivity, flood fill, cycle detection, and tree post/in-order.",
                "summary_zh": "以遞迴或堆疊走訪, 適用連通性, Flood Fill, 環偵測與樹的後序/中序遍歷.",
            },
            "Topological Sort": {
                "slug": "topological-sort",
                "title_zh": "拓撲排序 (Topological Sort)",
                "summary": "Kahn's in-degree queue ordering for DAG dependency resolution and cycle detection.",
                "summary_zh": "Kahn 入度佇列排序, 用於 DAG 依賴解析與環偵測.",
            },
            "Shortest Path": {
                "slug": "shortest-path",
                "title_zh": "最短路徑 (Shortest Path)",
                "summary": "Dijkstra (non-negative weights), Bellman-Ford (K-stop / negative edges), Floyd-Warshall.",
                "summary_zh": "Dijkstra (非負權重), Bellman-Ford (K 站限制/負權邊) 與 Floyd-Warshall.",
            },
            "MST": {
                "slug": "mst",
                "title_zh": "最小生成樹 (MST)",
                "summary": "Kruskal, Prim, and Borůvka for minimum spanning trees/forests and bottleneck edges.",
                "summary_zh": "Kruskal, Prim 與 Borůvka, 用於最小生成樹/森林與瓶頸邊問題.",
            },
            "Max Flow": {
                "slug": "max-flow",
                "title_zh": "最大流 (Max Flow)",
                "summary": "Edmonds-Karp augmenting path BFS for maximum s-t network flow.",
                "summary_zh": "Edmonds-Karp 增廣路徑 BFS, 計算 s-t 網路最大流量.",
            },
            "SCC": {
                "slug": "scc",
                "title_zh": "強連通分量 (SCC)",
                "summary": "Tarjan's single-pass DFS low-link algorithm for strongly connected components.",
                "summary_zh": "Tarjan 單次 DFS low-link 演算法, 找出有向圖強連通分量.",
            },
        },
    },
    "prefix": {
        "title": "Prefix Sum & Difference Array",
        "title_zh": "前綴和與差分陣列 (Prefix Sum & Diff Array)",
        "summary": "Precomputed cumulative sums for O(1) range queries and difference arrays for O(1) range updates.",
        "summary_zh": "預計算累加和支援 O(1) 區間查詢, 差分陣列支援 O(1) 區間更新.",
        "complexity": "Build O(N), Query/Update O(1)",
        "complexity_zh": "建構 O(N), 查詢/更新 O(1)",
        "algos": {
            "Prefix Sum / Diff Array": {
                "slug": "prefix-sum-diff-array",
                "title_zh": "前綴和 / 差分陣列 (Prefix Sum / Diff Array)",
                "summary": "Running prefix sums (often paired with HashMap) and difference arrays for range updates.",
                "summary_zh": "累加前綴和 (常搭配 HashMap) 與區間更新專用差分陣列.",
            }
        },
    },
    "search": {
        "title": "Search & Selection",
        "title_zh": "搜尋與選擇 (Search & Selection)",
        "summary": "Logarithmic binary search on sorted arrays or monotonic answer spaces, plus QuickSelect for O(N) average K-th element.",
        "summary_zh": "在排序陣列或單調答案空間進行對數時間二分搜尋, 並以 QuickSelect 平均 O(N) 找第 K 大元素.",
        "complexity": "Binary Search O(log N), QuickSelect O(N) avg",
        "complexity_zh": "二分搜尋 O(log N), QuickSelect 平均 O(N)",
        "algos": {
            "Binary Search": {
                "slug": "binary-search",
                "title_zh": "二分搜尋 (Binary Search)",
                "summary": "Halving search intervals on sorted/rotated arrays or monotonic feasibility predicates.",
                "summary_zh": "在排序/旋轉陣列或單調可行性條件上不斷將搜尋區間減半.",
            }
        },
    },
    "sort": {
        "title": "Sorting & Divide and Conquer",
        "title_zh": "排序與分治法 (Sorting & Divide and Conquer)",
        "summary": "Comparison sorts (MergeSort, QuickSort, HeapSort) and divide-and-conquer inversion counting.",
        "summary_zh": "比較排序 (MergeSort, QuickSort, HeapSort) 與分治逆序對計數.",
        "complexity": "O(N log N) time",
        "complexity_zh": "時間 O(N log N)",
        "algos": {
            "Sorting": {
                "slug": "sorting",
                "title_zh": "排序 (Sorting)",
                "summary": "Ordering elements or intervals to enable greedy sweeps and two-pointer scans.",
                "summary_zh": "排列元素或區間, 以搭配貪婪掃描或雙指標.",
            },
            "Divide & Conquer": {
                "slug": "divide-conquer",
                "title_zh": "分治法 (Divide & Conquer)",
                "summary": "Splitting into independent subproblems and merging results (e.g. inversion count).",
                "summary_zh": "將問題拆成獨立子問題並合併結果 (如逆序對計數).",
            },
        },
    },
    "stringalgo": {
        "title": "String Algorithms",
        "title_zh": "字串演算法 (String Algorithms)",
        "summary": "Linear-time pattern matching and palindrome algorithms: KMP, Z-algorithm, Rabin-Karp, Aho-Corasick, and Manacher.",
        "summary_zh": "線性時間模式比對與迴文演算法: KMP, Z-algorithm, Rabin-Karp, Aho-Corasick 與 Manacher.",
        "complexity": "O(N + M) for KMP/Z/Manacher",
        "complexity_zh": "KMP/Z/Manacher 為 O(N + M)",
        "algos": {},
    },
    "twopointers": {
        "title": "Two Pointers & Sliding Window",
        "title_zh": "雙指標與滑動視窗 (Two Pointers & Sliding Window)",
        "summary": "Coordinated index pairs (converging, fast/slow, or variable-width window) avoiding O(N²) nested scans.",
        "summary_zh": "透過協同移動的雙指標 (對撞, 快慢或可變寬度視窗), 避免 O(N²) 巢狀掃描.",
        "complexity": "O(N) time, O(1) or O(K) space",
        "complexity_zh": "時間 O(N), 空間 O(1) 或 O(K)",
        "algos": {
            "Two Pointers": {
                "slug": "two-pointers",
                "title_zh": "雙指標 (Two Pointers)",
                "summary": "Left/right converging pointers, fast/slow cycle pointers, or center expansion.",
                "summary_zh": "左右對撞指標, 快慢判環指標或中心擴散法.",
            },
            "Sliding Window": {
                "slug": "sliding-window",
                "title_zh": "滑動視窗 (Sliding Window)",
                "summary": "Expandable/shrinkable window maintaining frequency or sum invariants in O(N).",
                "summary_zh": "可擴張/收縮的視窗, 在 O(N) 內維護頻率或總和不變量.",
            },
        },
    },
}

GENERAL_ALGOS: dict[str, dict] = {
    "Greedy": {
        "folder": "greedy",
        "title_zh": "貪婪演算法 (Greedy)",
        "summary": "Locally optimal choice at each step backed by an exchange argument or monotonic invariant.",
        "summary_zh": "每步做局部最佳選擇, 並以交換論證或單調不變量保證全域最佳.",
    },
    "Kadane": {
        "folder": "kadane",
        "title_zh": "Kadane 演算法",
        "summary": "Single-pass DP/greedy scan tracking the best subarray ending at the current index in O(N) / O(1).",
        "summary_zh": "單次掃描 DP/貪婪, 以 O(N) 時間 O(1) 空間追蹤以當前索引結尾的最佳子陣列.",
    },
    "Math / Number Theory": {
        "folder": "math_number_theory",
        "title_zh": "數學 / 數論 (Math / Number Theory)",
        "summary": "GCD, prime sieves, modular arithmetic, divisor factorization, and parity invariants.",
        "summary_zh": "最大公因數 (GCD), 質數篩, 同餘運算, 因數分解與奇偶不變量.",
    },
    "Simulation": {
        "folder": "simulation",
        "title_zh": "模擬 (Simulation)",
        "summary": "Step-by-step state machine or coordinate/heading simulation following problem rules.",
        "summary_zh": "依題目規則逐步執行狀態機或座標/方向模擬.",
    },
    "Design": {
        "folder": "design",
        "title_zh": "系統/資料結構設計 (Design)",
        "summary": "Composing multiple data structures (e.g. HashMap + DoublyLinkedList, Dual Heap) to meet strict O(1)/O(log N) APIs.",
        "summary_zh": "組合多種資料結構 (如 HashMap + 雙向鏈結串列, 雙堆) 以滿足嚴格的 O(1)/O(log N) API.",
    },
    "Linear Scan": {
        "folder": "linear_scan",
        "title_zh": "線性掃描 (Linear Scan)",
        "summary": "Single or few O(N) passes maintaining running state, counters, or in-place index placement.",
        "summary_zh": "單次或少次 O(N) 遍歷, 維護即時狀態, 計數器或原地索引歸位.",
    },
}


def get_ds_href(ds_name: str, base_prefix: str) -> str:
    folder = DS_CATALOG[ds_name]["folder"]
    return f"{base_prefix}data_structure/{folder}/index.html"


def get_algo_href(algo_name: str, base_prefix: str) -> str:
    for domain, info in ALGO_DOMAIN_CATALOG.items():
        if algo_name in info["algos"]:
            slug = info["algos"][algo_name]["slug"]
            return f"{base_prefix}algo/{domain}/index.html#{slug}"
    if algo_name in GENERAL_ALGOS:
        folder = GENERAL_ALGOS[algo_name]["folder"]
        return f"{base_prefix}algo/{folder}/index.html"
    return f"{base_prefix}algo/index.html"
