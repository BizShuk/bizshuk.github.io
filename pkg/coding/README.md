# coding/ — 演算法與高階程式評測研究 (Algorithmic Problem Solving & Code Evaluation)

本專案收錄各大技術評測（如 HackerRank、LeetCode 等）中高鑑別度演算法題型的架構分析、實作範例與單元測試。

## 評測範圍與備考策略 (OA Scope & Preparation Strategy)

以下演算法在實際工程非常重要，但在限時 45–70 分鐘的 Coding OA 中幾乎不會要求手寫，備考時應直接跳過：

1. **GNN / Graph Embedding / Random Walk**（如 Node2Vec、Pixie）：屬於機器學習與資料探勘領域，非傳統資料結構 OA 範圍。
2. **Network Flow / Max-Flow Min-Cut**（如 Ford-Fulkerson、Dinic）：除了極少數頂級量化交易公司（Quant）的 Hard 題，一般科技公司 OA 幾乎不考。
3. **一般圖著色（General Graph Coloring）**：屬於 NP-Hard 問題，OA 頂多考 Backtracking 暴搜，不會考近似演算法。
4. **Hopcroft-Karp / 匈牙利演算法**：一般二分圖匹配題目極為罕見。
5. **圖同構判定（Graph Isomorphism）**：純理論題，OA 絕不出現。

## 模組組織 (Modules)

每題皆採 `<level>/<tag>/<question>/` 三層目錄, 內含 `README.md` (YAML frontmatter + 拆解), 對應 `.go` (entry 或元件), 與 `_test.go` (table-driven). `tag` 是第二層路徑, 採用 `company` > `platform` > `general` 優先序決定. `README.md` 開頭 frontmatter 攜帶 `platform`, `level`, 可選 `company` 與 `number`, 以及演進階段 `time_complexity` 與 `space_complexity`. 公司白名單與 `platform`/`company` 獨立欄位規則見 [`docs/terminology.md`](docs/terminology.md).

```tree
easy/
├── google/
│   ├── invert_binary_tree/                      # LC 226: UI Mirror Transposition, DFS Post-order vs BFS Queue, O(N)
│   └── latest_time_by_replacing_hidden_digits/  # LC 1736: High-digit-first Greedy Fill vs 1440 Enumeration, O(1)
├── govtech/
│   ├── merge_strings_alternately/               # LC 1768 / GovTech OA: Two-Pointer Alternating Builder, O(N+M) / O(N+M)
│   ├── pivot_index/                             # LC 724 / GovTech OA: Running Left Sum Equilibrium Scan, O(N) / O(1)
│   └── volcanic_rock_intersection/              # LC 350 / GovTech OA: Frequency Map Multiset Intersection + Desc Sort, O(N+M+K log K)
├── leetcode/
│   ├── fizz_buzz/                               # LC 412: ByteBuffer / String Buffer Single-Flush Formatter, O(N) / O(N)
│   ├── last_stone_weight/                       # LC 1046: Max-Heap Pairwise Smasher, O(N log N) / O(N)
│   ├── linked_list_cycle/                       # Floyd Tortoise & Hare (Strategy vs Visited Set), O(1) space
│   ├── maximum_depth_of_binary_tree/            # LC 104: DFS Post-order Height vs BFS Level-order, O(N)
│   ├── merge_two_sorted_lists/                  # LC 21: Sentinel Splicer + Two-Pointer Greedy Merge, O(m+n) / O(1)
│   ├── relative_ranks/                          # LC 506: PriorityQueue Leaderboard & Placement Mapping, O(N log N) / O(N)
│   └── two_sum/                                 # Complement Hash Index, one pass O(n)
└── visa/
    ├── merge_sorted_arrays/                     # LC 88: Three-Pointer Backward Merge, O(M+N) / O(1)
    └── minimum_coins_needed/                    # CC MINCOINSREQ: Greedy Max Notes Modulo Change, O(1) / O(1)
medium/
├── amazon/
│   ├── max_server_redundancy/                   # Amazon OA: Dual Kadane Subarray Extremes + Discrete IVT, O(N) / O(1)
│   └── validate_binary_search_tree/             # LC 98: Inherited Boundary (low, high) vs In-order Monotonic Walk, O(N)
├── bytedance/
│   ├── lru_cache/                               # LC 146: HashMap + Doubly Linked List, O(1) Get/Put
│   └── merge_intervals/                         # LC 56: Sort by Start + Sweep Merge, O(N log N)
├── citadel/
│   ├── insert_delete_getrandom_o1/              # LC 380: Array + HashMap Swap-and-Pop, O(1)
│   └── longest_subarray_at_most_k_frequency/    # LC 2958: Sliding Window + Frequency Map, O(N)
├── google/
│   ├── delayed_projects/                        # Google OA: Kahn Cycle Detection + Multi-Source BFS/DFS Propagation, O(V+E+V log V)
│   ├── maximum_level_sum_of_a_binary_tree/      # LC 1161: BFS Level-Order Batching vs DFS Depth Bucket Sum, O(N)
│   ├── min_amplitude_after_three_modifications/ # LC 1509: Top-4 / Bottom-4 Boundary Scan + 4 Removal Plans, O(N)
│   ├── minimum_swaps_to_make_sequences_increasing/ # LC 801: Keep/Swap Two-State Rolling DP, O(N) / O(1)
│   └── number_of_islands/                       # LC 200: Grid Flood-Fill DFS, O(R·C)
├── govtech/
│   ├── book_store_articles/                     # GovTech OA: 0-1 Knapsack Double-Read Capacity Halving DP, O(N·P) / O(P)
│   ├── mars_rover/                              # GovTech Live: OOP Plateau Occupancy + Modular Heading Simulation, O(R·C) / O(R)
│   ├── pairs_satisfying_math_conditions/        # GovTech OA: Modulo Remainder Map + Sorted Abs-Bound Two-Pointer, O(N log N)
│   ├── subarray_permutation/                    # GovTech OA: Position Index Span Invariant (maxIdx-minIdx+1==k), O(N) / O(N)
│   ├── tic_tac_toe/                             # LC 348 / GovTech OA: O(1) Row/Col/Diag Signed Line Counters, O(1) / O(N)
│   └── vaccination_dosage_management/           # GovTech Live: Defensive Record Sanitizer + Regimen Interval Policy, O(R log R)
├── hackerrank/
│   ├── balanced_forest/                         # Tree DP & Cut Optimization
│   ├── coin_change/                             # Unbounded Knapsack DP
│   ├── contacts/                                # Prefix Trie Frequency
│   ├── roads_and_libraries/                     # Graph Traversal & Connected Components
│   └── shortest_reach/                          # Dijkstra's Algorithm
├── leetcode/
│   ├── asteroid_collision/                      # LC 735 Ext: Stack Survivor Tracking + Pairwise Collision Resolver, O(N)
│   ├── buy_and_sell_stock/                      # Valley-to-Peak Run Scanner (Greedy), O(n)
│   ├── furthest_building_you_can_reach/         # LC 1642: Min-Heap Greedy Ladder Reservation + Brick Swap, O(N log L) / O(L)
│   ├── group_anagrams/                          # Canonical Signature (Strategy) + Hash Bucketing
│   ├── max_subarray_sum/                        # Kadane Scanner (restart on negative run), O(n) / O(1)
│   ├── merge_intervals/                         # Sort by Start + Sweep Merge, O(n log n)
│   ├── number_of_islands/                       # Row-major Union-Find sweep (up/left), O(R·C)
│   ├── palindromic_substrings/                  # LC 647: Expand Around 2n-1 Centers, O(n^2) / O(1)
│   ├── rotation_count/                          # Binary Search for Minimum (compare with hi), O(log n) / O(1)
│   ├── search_in_rotated_sorted_array/          # LC 33: reuse Rotation Pivot + Binary Search the covering run, O(log n) / O(1)
│   └── task_scheduler/                          # LC 621: Max-Heap Task Frequency + FIFO Cooldown Queue, O(TotalCycles) / O(1)
├── meta/
│   ├── binary_tree_level_order_traversal/       # LC 102: FIFO Queue Batching vs DFS Depth Grouping, O(N)
│   ├── lowest_common_ancestor_binary_tree/      # LC 236: Post-order Divide & Conquer vs Parent Pointer Map, O(N)
│   ├── minimum_remove_to_make_valid_parentheses/ # LC 1249: Stack Unmatched Indices + Mask Rebuild, O(N)
│   ├── simplify_path/                           # LC 71: Stack Canonical Path Normalization, O(N)
│   └── subarray_sum_equals_k/                   # LC 560: Prefix Sum + Frequency HashMap, O(N)
├── grab/
│   └── cheapest_flights_within_k_stops/         # LC 787: Double-Buffered Bellman-Ford K+1 Relaxations, O(K·E)
├── optiver/
│   └── course_schedule_ii/                      # LC 210: Kahn Topological Sort, O(V+E)
└── visa/
    ├── alternating_parity_operations/           # Visa OA: Greedy Dual-Template Division Throttling, O(N log M) / O(1)
    ├── circular_robot_path/                     # LC 1041: Finite Coordinate Simulation + Heading Invariant, O(N) / O(1)
    ├── jump_game/                               # LC 55: Greedy Farthest Reach Horizon, O(N) / O(1)
    ├── longest_common_prefix_lookup/            # LC 3043: Decimal Digit Trie BIN Routing Prefix Matching, O((M+N) log₁₀ V) / O(M)
    ├── longest_common_subsequence/              # LC 1143: 2D Rolling Tabulation Matrix, O(M·N) / O(min(M,N))
    ├── longest_palindromic_substring/           # LC 5: 2N-1 Bidirectional Center Expansion, O(N²) / O(1)
    ├── matrix_growing_colors/                   # Visa OA: Multi-Source Grid Expansion + Collision Arbitration, O(R·C)
    ├── maximum_a_using_special_keyboard/        # LC 651: Keystroke Multiplier DP + Copy Breakpoint, O(N²) / O(N)
    ├── minimize_maximum_component_cost/         # LC 3613 / Visa OA: Kruskal Bottleneck Spanning Forest vs Binary Search DSU, O(E log E) / O(V+E)
    ├── minimum_coins/                           # LC 322: Unbounded Knapsack DP Bottom-up Tabulation, O(D·A) / O(A)
    ├── minimum_server_processing_time/          # Visa OA: Binary Search on Answer + Greedy Capacity Check, O(M + N log M) / O(N)
    └── second_most_frequent_word/               # CodeChef 1300: Hash Frequency Map + Second Extrema Scan, O(N·L) / O(U·L)
hard/
├── citadel/
│   ├── find_median_from_data_stream/            # LC 295: Dual Heap (MaxHeap + MinHeap), O(log N) / O(1)
│   └── minimum_window_substring/                # LC 76: Sliding Window Frequency Match, O(S+T)
├── general/
│   ├── edit_distance/                           # Word Ladder BFS + Wildcard Pattern Index (Interview Query)
│   └── strongly_connected_components/           # Tarjan SCC DFS Reduction + Kahn Topological BFS Scheduling, O(V+E)
├── google/
│   ├── count_of_smaller_numbers_after_self/     # LC 315: Merge Sort Inversion Count, O(N log N)
│   ├── dungeon_game/                            # LC 174: Reverse 1D Rolling DP, O(R·C) / O(C)
│   ├── gcd_sort_of_an_array/                    # LC 1998: SPF Sieve + Value-Prime Union-Find, O(M log log M + N log N)
│   ├── shortest_path_with_obstacles_elimination/# LC 1293: 3D State BFS + Dominance Pruning & Manhattan Fast Path, O(M·N·K)
│   └── split_array_largest_sum/                 # LC 410: Binary Search on Answer + Greedy Check, O(N log Sum)
├── govtech/
│   └── array_generator_service/                 # LC 829 / GovTech OA: Arithmetic Progression Divisor Factorization, O(√S) / O(1)
├── hackerrank/
│   ├── array_manipulation/                      # Difference Array / Range Updates
│   ├── bitmask_dp/                              # Traveling Salesperson & Assignment DP
│   ├── lowest_common_ancestor/                  # Binary Lifting LCA
│   ├── max_flow/                                # Dinic's Algorithm & Bipartite Matching
│   └── maximum_xor/                             # Binary Trie / Bitwise Matching
├── hrt/
│   ├── first_missing_positive/                  # LC 41: Cyclic In-Place Index Placement, O(N) / O(1)
│   └── sliding_window_maximum/                  # LC 239: Monotonic Deque, O(N) / O(K)
├── jumptrading/
│   └── permutation_sequence/                    # LC 60: Factorial Number System Indexing, O(N^2) / O(N)
├── leetcode/
│   ├── continuous_subarray_sum/                 # Prefix Sum Remainder + Earliest Index Map
│   ├── ipo/                                     # LC 502: Sort by Capital Threshold + Max-Heap Profit Rolling, O(N log N + K log N) / O(N)
│   ├── lru_cache/                               # Hash Map + Doubly Linked List, O(1) get/set
│   ├── minimum_cost_to_hire_k_workers/          # LC 857: Wage-Quality Ratio Sort + Max-Heap Quality Sliding Window, O(N log N + N log K) / O(K)
│   ├── trapping_rain_water/                     # Two Pointers + Running Max Boundary, O(n) / O(1)
│   └── word_ladder_ii/                          # LC 126: BFS Predecessor DAG + DFS Backtracking, O(N·L² + |Paths|·L)
├── meta/
│   └── trapping_rain_water/                     # LC 42: Two Pointers + Running Max Boundary, O(N) / O(1)
└── visa/
    ├── cross_border_refueling_relay/            # LC 871: Max-Heap Greedy Liquidity Reserve Replenishment, O(N log N) / O(N)
    ├── maximal_score_k_operations/              # LC 2530: Max-Heap Credit Pool Extraction + Ceiling Decay, O(K log N + N) / O(N)
    ├── package_processing_centers/              # Visa OA: Cyclic Queue Routing + Saturation Reset, O(L·N) / O(N)
    └── sum_of_consecutive_numbers/              # LC 829: Arithmetic Progression Factorization, O(√N) / O(1)
```

## 執行與測試 (Running & Testing)

執行所有測試：
```bash
go test ./...
```

執行特定層級或 tag：
```bash
go test ./medium/...
go test ./medium/leetcode/...
go test ./medium/hackerrank/...
go test ./hard/general/...
```

執行單一題目：
```bash
go test ./medium/hackerrank/shortest_reach/...
```

## 整合示例 (Integration Run)

每題除 table-driven 單元測試外, 另有整合示例: 先分別呼叫各元件, 再呼叫 entry point,
於同一段輸出裡呈現 `元件 → 組合` 的關係, 預期輸出寫在 `// Output:` 區塊.

| 情境 | 檔名 | 函式 |
| --- | --- | --- |
| 單一示例 | `example.go` | `Example_integration` |
| 多個示例 | `example_<feature>.go` 或 `example_<n>.go` | `Example_<feature>` / `Example_<n>` |

示例檔不帶 `_test` 後綴, 隨套件編譯但`不由 go test 執行`; 正確性由各題的
`<question>_test.go` 負責.

```bash
go build ./...
```

## AI 面試題庫 (AI Interview Questions)

`pkg/career-roadmap/ai/docs/` 收錄 AI 工程師面試題庫, 鏡像公開來源 repo
`pallavi-shekhar/ai-engineering-interview-questions-company-wise`. 按 13 個 AI 主題切片,
每題一個 content-addressed Markdown 檔 (`<slug>-<sha1[6]>.md`), 配 master
`README.md` + per-topic README + `by-company.md` 反向索引 + `terminology.md`
schema 規範. 詳見 [`pkg/career-roadmap/ai/docs/README.md`](../career-roadmap/ai/docs/README.md).
