---
platform: leetcode
level: medium
company: meta
number: LC-102
time_complexity: easy O(N x N) -> hard O(N)
space_complexity: easy O(N) -> hard O(W)
---

# Binary Tree Level Order Traversal

LeetCode 102, medium, Binary Tree. <https://leetcode.com/problems/binary-tree-level-order-traversal/>. Business analogy: social network connection degree broadcast — partitioning members into discrete cohorts by network distance (1st-degree connections, 2nd-degree connections) to orchestrate tiered notification dispatches.

## Problem

Given the root of a binary tree, return the level order traversal of its nodes' values (i.e., from left to right, level by level).

```go
type TreeNode = ds.TreeNode[int]

func LevelOrder(root *TreeNode) [][]int
```

Constraints:

- The number of nodes in the tree is in the range `[0, 2000]`.
- `-1000 <= Node.val <= 1000`.

Example: `root = [3,9,20,null,null,15,7]` -> `[[3],[9,20],[15,7]]`.

```mermaid
graph TD
    subgraph Level0["Level 0: [3]"]
        N3["3"]
    end
    subgraph Level1["Level 1: [9, 20]"]
        N9["9"]
        N20["20"]
    end
    subgraph Level2["Level 2: [15, 7]"]
        N15["15"]
        N7["7"]
    end

    N3 --> N9
    N3 --> N20
    N20 --> N15
    N20 --> N7
```

## 解題口訣

> **口訣:** 每輪迴圈先鎖定當前 queue 長度 `levelSize`, 固定彈出該層節點並依序把左右子節點入列. 一輪剛好收完一整層, 直到 queue 清空.

## Data Structures

| Structure        | Stores                                  | Why it fits                                                  | Cost                             |
| ---------------- | --------------------------------------- | ------------------------------------------------------------ | -------------------------------- |
| `TreeNode`       | value, left child, right child          | tree node representation                                     | -                                |
| `QueueTraverser` | FIFO queue of nodes for current breadth | batches current queue size into one level slice              | $O(N)$ time, $O(W)$ extra memory |
| `DFSTraverser`   | recursion stack + level index           | appends node value to `levels[currentDepth]` one level slice | $O(N)$ time, $O(W)$ extra memory |
| `DFSTraverser`   | recursion stack + level index           | appends node value to `levels[currentDepth]`                 | $O(N)$ time, $O(H)$ stack frames |

## Solving Direction

- BFS level batching invariant: when starting each outer loop iteration, the queue contains exclusively all nodes at depth $D$.
- Snapshot queue length `levelSize = len(queue)`.
- Loop exactly `levelSize` times: pop front node, record its value, enqueue non-nil left and right children.
- DFS alternative: maintain `currentDepth` parameter. If `currentDepth == len(levels)`, append a new empty level slice. Append node value to `levels[currentDepth]`, then recurse left and right with `currentDepth + 1`.

## Sub-problems

1. Tree node serialization -> `tree_codec.go` (`TreeFromSlice`, `TreeToSlice`), $O(N)$.
2. Queue-based BFS level batching -> `queue_traverser.go` (`QueueTraverser.Traverse`), $O(N)$ time, $O(W)$ space.
3. DFS depth-indexed grouping -> `dfs_traverser.go` (`DFSTraverser.Traverse`), $O(N)$ time, $O(H)$ space.
4. Level traverser strategy interface -> `level_traverser.go` (`LevelTraverser`), strategy abstraction.
5. Entry point wiring judge API -> `binary_tree_level_order_traversal.go` (`LevelOrder`), $O(N)$.

## Composition

```mermaid
flowchart TD
    Client["Client / Judge API"] --> Entry["LevelOrder (Entry Point)"]
    subgraph Traversers["Level Order Strategies"]
        Queue["QueueTraverser (Queue BFS Batching)"]
        DFS["DFSTraverser (Depth Index DFS Grouping)"]
    end
    Entry --> Queue
    Entry -.->|Alternative Strategy| DFS
```

## Edge Cases

- Empty tree (`root == nil`): returns empty slice `[][]int{}`.
- Single node tree: returns `[[val]]`.
- Linear skewed tree (depth $N$): returns $N$ single-element slices.
- Perfectly balanced complete binary tree.
- Sparse tree with irregular gaps.
