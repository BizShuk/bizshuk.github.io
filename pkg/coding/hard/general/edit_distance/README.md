---
platform: general
level: hard
time_complexity: easy O(N x N x L) -> hard O(N x L x L)
space_complexity: easy O(N x L) -> hard O(N x L x L)
---

# Edit Distance in a Word Ladder

general (from Interview Query), hard, Data Structures & Algorithms. Business analogy: the fewest single-field edits that move a record from one valid state to another, where every intermediate state must also be valid.

## Problem

Given `beginWord`, `endWord`, and a dictionary `wordList`, return the minimum number of single-letter changes that turn `beginWord` into `endWord`. Every intermediate word must be in `wordList`. Return `-1` when no transformation exists.

```go
func EditDistance(beginWord, endWord string, wordList []string) int
```

Constraints (assumed, typical for this question): all words have the same length `L`, lower-case `a-z`, `N = len(wordList)` up to `5000`, `L` up to `10`.

Example: `hit -> hot -> dot -> dog -> cog` with `["hit","hot","dot","dog","cog"]` gives `4`. The answer counts **changes (edges)**, not words, unlike LeetCode 127.

## 解題口訣

> **口訣:** 用萬用字元模式 (如 h*t) 預先建鄰接索引取代兩兩比對, 再從 beginWord 執行無權圖 BFS 逐層擴散, 第一次碰到 endWord 的步數即最短編輯距離.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `map[string][]string` pattern index | `h*t -> [hit, hot]` | neighbours of a word = words sharing one wildcard pattern, no pairwise compare | build `O(N·L²)`, lookup `O(L²)` |
| queue (slice) | words at the current BFS frontier | BFS on an unweighted graph finds the shortest path first | `O(1)` push/pop |
| `map[string]bool` visited | words already reached | each word enqueued once, prevents cycles | `O(1)` |

## Solving Direction

- Words are graph nodes; an edge joins two words that differ in exactly one letter.
- Every edge costs 1, so BFS from `beginWord` level by level returns the minimum change count.
- Naive neighbour search compares every pair: `O(N²·L)` = `2.5·10⁸` for `N = 5000`. The wildcard pattern index replaces this with `O(N·L²)`.
- Invariant: a word is marked visited when enqueued, so its first recorded distance is the shortest.

## Sub-problems

1. Find all dictionary words one letter away from a word → `word_graph.go` (`WordGraph.Neighbors`), `O(L²)` per call plus the neighbours returned.
2. Shortest hop count between two nodes in an unweighted graph → `bfs.go` (`ShortestPath.Distance`, depends on a `Graph` interface), `O(V + E)`.
3. Validate inputs and wire 1 into 2 → `edit_distance.go` (`EditDistance`), `O(1)` extra.

## Composition

`EditDistance` rejects an `endWord` missing from the dictionary and returns `0` when `beginWord == endWord`. It builds a `WordGraph` from `wordList` plus `beginWord`, then asks `ShortestPath` for the distance. `ShortestPath` sees only the `Graph` interface (Strategy), so a variant with weighted edits swaps it for Dijkstra, and a variant with insert/delete edits swaps `WordGraph` for a graph with different neighbour rules.

## Edge Cases

- `beginWord == endWord` returns `0`, even when other words exist.
- `endWord` not in `wordList` returns `-1`.
- `beginWord` not in `wordList` is still a valid start.
- Disconnected dictionary with `endWord` present returns `-1`.
- Duplicate words in `wordList` do not change the answer.
- Words of different length are never neighbours.

## Related Problems

- [Word Ladder II (LC-126)](../../leetcode/word_ladder_ii/README.md): 同樣基於單字圖與通配符模式索引 (Wildcard Pattern Indexing)，本題求最短邊數距離 (BFS)，而 Word Ladder II 進一步結合 BFS 最短前驅 DAG 與 DFS 深度回溯以完整輸出所有最短轉換路徑。

