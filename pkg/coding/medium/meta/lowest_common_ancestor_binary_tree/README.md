---
platform: leetcode
level: medium
company: meta
number: LC-236
time_complexity: easy O(N) -> hard O(N)
space_complexity: easy O(N) -> hard O(H)
---

# Lowest Common Ancestor of a Binary Tree

LeetCode 236, medium, Binary Tree. <https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/>. Business analogy: corporate governance approval chain resolver — identifying the closest mutual reporting executive between two employees in an enterprise hierarchical tree.

## Problem

Given a binary tree, find the lowest common ancestor (LCA) of two given nodes `p` and `q`.

According to the definition of LCA on Wikipedia: “The lowest common ancestor is defined between two nodes `p` and `q` as the lowest node in `T` that has both `p` and `q` as descendants (where we allow **a node to be a descendant of itself**).”

```go
type TreeNode = ds.TreeNode[int]

func LowestCommonAncestor(root, nodeP, nodeQ *TreeNode) *TreeNode
```

Constraints:
- The number of nodes in the tree is in the range `[2, 10^5]`.
- `-10^9 <= Node.val <= 10^9`.
- All `Node.val` are **unique**.
- `p != q`.
- `p` and `q` will exist in the tree.

Example: `root = [3,5,1,6,2,0,8,null,null,7,4]`, `p = 5`, `q = 1` -> `3`.

```mermaid
graph TD
    N3["3 (Lowest Common Ancestor)"]
    N5["5 (Target P)"]
    N1["1 (Target Q)"]
    N6["6"]
    N2["2"]
    N0["0"]
    N8["8"]
    N7["7"]
    N4["4"]

    N3 ==> N5
    N3 ==> N1
    N5 --> N6
    N5 --> N2
    N2 --> N7
    N2 --> N4
    N1 --> N0
    N1 --> N8

    style N3 fill:#aaffaa,stroke:#008800
    style N5 fill:#aaddff,stroke:#0066cc
    style N1 fill:#aaddff,stroke:#0066cc
```

## 解題口訣

> **口訣:** 後序走訪遇 `nil`, `p`, `q` 直接回傳自己; 左右子樹皆回傳非空代表分居兩側, 當前節點即為 LCA. 若只有單邊非空則往上透傳.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `TreeNode` | value, left child, right child | tree node representation | - |
| `PostOrderFinder` | recursion stack frames | returns target node when found; ancestor node where both subtrees return non-nil is LCA | $O(N)$ time, $O(H)$ stack frames |
| `ParentMapFinder` | `map[*TreeNode]*TreeNode` (child-to-parent) + visited set | traces ancestor paths from $p$ and $q$ back to root | $O(N)$ time, $O(N)$ auxiliary hash map space |

## Solving Direction

- Invariant: in post-order traversal, if a node's left subtree contains $p$ and right subtree contains $q$ (or vice versa), the node is their LCA.
- If the current node is itself $p$ or $q$, and one of its subtrees contains the other target, the current node is the LCA (descendant of itself).
- Recursive divide-and-conquer:
  1. Base case: if `root == nil || root == p || root == q`, return `root`.
  2. Recurse: `leftResult = find(root.Left)`, `rightResult = find(root.Right)`.
  3. Combine: if both `leftResult` and `rightResult` are non-nil, `root` is LCA. If only one is non-nil, propagate that non-nil result upwards.
- Parent map approach: traverse tree building child-to-parent pointers. Record all ancestors of $p$ in a visited set. Walk ancestors of $q$; the first node in the visited set is LCA.

## Sub-problems

1. Tree node serialization & pointer lookup -> `tree_codec.go` (`TreeFromSlice`, `FindNodeByVal`), $O(N)$.
2. Post-order DFS divide-and-conquer -> `post_order_finder.go` (`PostOrderFinder.FindLCA`), $O(N)$ time, $O(H)$ space.
3. Parent map & ancestor path tracer -> `parent_map_finder.go` (`ParentMapFinder.FindLCA`), $O(N)$ time, $O(N)$ space.
4. LCA finder strategy interface -> `lca_finder.go` (`LCAFinder`), strategy abstraction.
5. Entry point wiring judge API -> `lowest_common_ancestor_binary_tree.go` (`LowestCommonAncestor`), $O(N)$.

## Composition

```mermaid
flowchart TD
    Client["Client / Judge API"] --> Entry["LowestCommonAncestor (Entry Point)"]
    subgraph Finders["LCA Resolution Strategies"]
        PostOrder["PostOrderFinder (Divide & Conquer Post-order)"]
        ParentMap["ParentMapFinder (Child-to-Parent Pointer Map)"]
    end
    Entry --> PostOrder
    Entry -.->|Alternative Strategy| ParentMap
```

## Edge Cases

- Direct parent-child relation (`p` is parent of `q`): LCA is `p`.
- `p` and `q` in completely opposite subtrees of root: LCA is `root`.
- Deeply nested siblings: LCA is their immediate shared parent.
- Two nodes in a skewed single-branch tree.

## Related Problems

- [Lowest Common Ancestor & Tree Distance (Binary Lifting)](../../../hard/hackerrank/lowest_common_ancestor/README.md): 針對通用多叉樹或大規模線上高頻查詢情境，使用倍增法 (Binary Lifting) 達成 $O(N \log N)$ 預處理、$O(\log N)$ 查詢 LCA 與兩點距離。

