---
platform: leetcode
level: easy
number: LC-104
time_complexity: easy O(N) -> hard O(N)
space_complexity: easy O(N) -> hard O(W)
---

# Maximum Depth of Binary Tree

LeetCode 104, easy, Binary Tree. <https://leetcode.com/problems/maximum-depth-of-binary-tree/>. Business analogy: organizational hierarchy depth scanner — determining the maximum number of administrative levels from the executive root node down to the lowest leaf employee.

## Problem

Given the root of a binary tree, return its maximum depth. A binary tree's maximum depth is the number of nodes along the longest path from the root node down to the farthest leaf node.

```go
type TreeNode = ds.TreeNode[int]

func MaxDepth(root *TreeNode) int
```

Constraints:
- The number of nodes in the tree is in the range `[0, 10^4]`.
- `-100 <= Node.val <= 100`.

Example: `root = [3,9,20,null,null,15,7]` -> `3`.

```mermaid
graph TD
    N3["3 (Depth 1)"]
    N9["9 (Depth 2)"]
    N20["20 (Depth 2)"]
    N15["15 (Depth 3)"]
    N7["7 (Depth 3)"]

    N3 --> N9
    N3 --> N20
    N20 --> N15
    N20 --> N7
```

## 解題口訣

> **口訣:** 後序 DFS 回傳 1 + max(左子樹深度, 右子樹深度) 且空節點為 0; 或用 BFS 逐層清空佇列並累加層數.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `TreeNode` | value, left child, right child | canonical binary tree node representation | - |
| `DFSScanner` | recursive call frames | computes depth by post-order divide-and-conquer (`1 + max(left, right)`) | $O(N)$ time, $O(H)$ stack space |
| `BFSScanner` | FIFO queue of tree nodes | processes nodes level-by-level, incrementing level counter | $O(N)$ time, $O(W)$ queue space |

## Solving Direction

- Invariant: the depth of any subtree rooted at `node` is `0` if `node == nil`, otherwise `1 + max(depth(left), depth(right))`.
- DFS strategy: post-order traversal evaluates depths of left and right subtrees independently, taking the maximum and adding 1 for the current node.
- BFS strategy: uses a FIFO queue to consume all nodes at current depth `d` before advancing to `d + 1`. The loop count equals tree depth.
- Naive approach without early recursion termination wastes operations; both optimal methods visit each node exactly once in $O(N)$ time.

## Sub-problems

1. Tree node and level-order slice codec -> `tree_codec.go` (`TreeFromSlice`, `TreeToSlice`), $O(N)$.
2. Post-order DFS depth evaluation -> `depth_scanner.go` (`DFSScanner.MaxDepth`), $O(N)$ time, $O(H)$ space.
3. Level-order BFS queue scanning -> `depth_scanner.go` (`BFSScanner.MaxDepth`), $O(N)$ time, $O(W)$ space.
4. Entry point wiring judge API -> `maximum_depth_of_binary_tree.go` (`MaxDepth`), $O(N)$.

## Composition

```mermaid
flowchart TD
    Client["Client / Judge API"] --> Entry["MaxDepth (Entry Point)"]
    subgraph Strategy["Depth Computation Strategies"]
        DFS["DFSScanner (Post-order Traversal)"]
        BFS["BFSScanner (FIFO Queue Level Order)"]
    end
    Entry --> DFS
    Entry -.->|Alternative Strategy| BFS
```

## Edge Cases

- Empty tree (`root == nil`): returns `0`.
- Single node tree (`root.Left == nil && root.Right == nil`): returns `1`.
- Skewed tree (all left or all right): returns `N`.
- Complete binary tree: returns $\lfloor \log_2 N \rfloor + 1$.
- Unbalanced binary tree with different branch lengths.
