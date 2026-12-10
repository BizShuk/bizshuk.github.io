---
platform: leetcode
level: easy
company: google
number: LC-226
time_complexity: easy O(N) -> hard O(N)
space_complexity: easy O(H) -> hard O(1)
---

# Invert Binary Tree

LeetCode 226, easy, Binary Tree. <https://leetcode.com/problems/invert-binary-tree/>. Business analogy: UI mirror transposition engine — transforming a Left-to-Right (LTR) component tree into a Right-to-Left (RTL) layout where every subview and container flips horizontally while preserving its parent-child relations.

## Problem

Given the root of a binary tree, invert the tree, and return its root. Inverting a binary tree swaps the left and right subtrees for every node in the hierarchy.

```go
type TreeNode = ds.TreeNode[int]

func InvertTree(root *TreeNode) *TreeNode
```

Constraints:
- The number of nodes in the tree is in the range `[0, 100]`.
- `-100 <= Node.val <= 100`.

Example: `root = [4,2,7,1,3,6,9]` -> `[4,7,2,9,6,3,1]`.

```mermaid
graph TD
    subgraph Original["Original Tree"]
        O4["4"] --> O2["2"]
        O4 --> O7["7"]
        O2 --> O1["1"]
        O2 --> O3["3"]
        O7 --> O6["6"]
        O7 --> O9["9"]
    end

    subgraph Inverted["Inverted Tree"]
        I4["4"] --> I7["7"]
        I4 --> I2["2"]
        I7 --> I9["9"]
        I7 --> I6["6"]
        I2 --> I3["3"]
        I2 --> I1["1"]
    end
```

## 解題口訣

> **口訣:** 每個節點先交換左右子樹指標, 再遞迴 (或 BFS 佇列) 翻轉左右子樹; 空節點直接回傳.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `TreeNode` | value, left child, right child | canonical tree node representation | - |
| `TreeInverter` (recursive / iterative) | pointer swap operations | swaps left and right child pointers at each node | $O(N)$ time, $O(H)$ extra stack space |
| `QueueInverter` | FIFO queue for BFS level traversal | level-by-level pointer swapping without deep recursion | $O(N)$ time, $O(W)$ space |

## Solving Direction

- Invariant: after inverting node `u`, all descendants in its left subtree are mirrors of its original right subtree, and vice versa.
- Recursive post-order/pre-order: for each node, invert left subtree, invert right subtree, then swap `node.Left` and `node.Right`.
- Queue BFS approach: enqueue `root`, and while queue is non-empty, dequeue `currNode`, swap `currNode.Left` and `currNode.Right`, and enqueue non-nil children.
- In-place mutation: preserves existing nodes and requires zero additional node allocation.

## Sub-problems

1. Tree node and level-order serialization -> `tree_codec.go` (`TreeFromSlice`, `TreeToSlice`), $O(N)$.
2. Recursive DFS pointer swapping -> `recursive_inverter.go` (`RecursiveInverter.Invert`), $O(N)$ time, $O(H)$ stack.
3. Iterative BFS queue swapping -> `queue_inverter.go` (`QueueInverter.Invert`), $O(N)$ time, $O(W)$ queue.
4. Tree inverter strategy interface -> `tree_inverter.go` (`TreeInverter`), strategy abstraction.
5. Entry point wiring judge API -> `invert_binary_tree.go` (`InvertTree`), $O(N)$.

## Composition

```mermaid
flowchart TD
    Client["Client / Judge API"] --> Entry["InvertTree (Entry Point)"]
    subgraph Inverters["Tree Inverter Strategies"]
        Recursive["RecursiveInverter (DFS Post-order)"]
        Iterative["QueueInverter (BFS Level-order)"]
    end
    Entry --> Recursive
    Entry -.->|Alternative Strategy| Iterative
```

## Edge Cases

- Empty tree (`root == nil`): returns `nil`.
- Single node (`root.Left == nil && root.Right == nil`): returns `root` unchanged.
- Asymmetric tree with only left or only right children: children shift to the opposite side.
- Double inversion returns the original structure (`Invert(Invert(T)) == T`).
- Tree with negative values and duplicate values.
