---
platform: leetcode
level: medium
company: amazon
number: LC-98
time_complexity: easy O(N) -> hard O(N)
space_complexity: easy O(N) -> hard O(H)
---

# Validate Binary Search Tree

LeetCode 98, medium, Binary Search Tree. <https://leetcode.com/problems/validate-binary-search-tree/>. Business analogy: hierarchical price bracket compliance checker — validating that all products grouped into categorized sub-trees strictly fall within allowable inherited minimum and maximum pricing boundaries.

## Problem

Given the root of a binary tree, determine if it is a valid binary search tree (BST).

A valid BST is defined as follows:

- The left subtree of a node contains only nodes with keys **strictly less than** the node's key.
- The right subtree of a node contains only nodes with keys **strictly greater than** the node's key.
- Both the left and right subtrees must also be binary search trees.

```go
type TreeNode = ds.TreeNode[int]

func IsValidBST(root *TreeNode) bool
```

Constraints:

- The number of nodes in the tree is in the range `[1, 10^4]`.
- `-2^31 <= Node.val <= 2^31 - 1`.

Example: `root = [5,1,4,null,null,3,6]` -> `false` (root value 5 > right child value 4).

```mermaid
graph TD
    N5["5 (Root)"]
    N1["1 (Valid: 1 < 5)"]
    N4["4 (Invalid: 4 is in right subtree of 5, requires > 5)"]
    N3["3"]
    N6["6"]

    N5 --> N1
    N5 --> N4
    N4 --> N3
    N4 --> N6

    style N4 fill:#ff9999,stroke:#cc0000
```

## 解題口訣

> **口訣:** 每個節點不只比對直接左右子節點, 必須沿樹往下傳遞祖先限定的嚴格開區間 (low, high) 邊界 (或驗證中序走訪嚴格遞增).

## Data Structures

| Structure           | Stores                                    | Why it fits                                                      | Cost                            |
| ------------------- | ----------------------------------------- | ---------------------------------------------------------------- | ------------------------------- |
| `TreeNode`          | value, left child, right child            | tree node representation                                         | -                               |
| `BoundaryValidator` | inherited lower and upper bounds (`*int`) | enforces $(low, high)$ range check at each node                  | $O(N)$ time, $O(H)$ stack space |
| `InOrderValidator`  | predecessor node value                    | tree node representation                                         | -                               |
| `BoundaryValidator` | inherited lower and upper bounds (`*int`) | enforces $(low, high)$ range check at each node                  | $O(N)$ time, $O(H)$ stack space |
| `InOrderValidator`  | predecessor node value                    | checks if in-order traversal yields strictly increasing sequence | $O(N)$ time, $O(H)$ stack space |

## Solving Direction

- Invariant for boundary check: for each node with value $V$, every node in its left subtree must be $< V$, and every node in its right subtree must be $> V$.
- Merely checking `left.Val < root.Val < right.Val` locally is insufficient: deep nodes must satisfy inherited boundaries from ancestors up to root.
- Boundary approach: pass pointer to minimum allowable bound and maximum allowable bound down the recursive stack. Root starts with $(-\infty, +\infty)$.
- In-order approach: a valid BST's in-order traversal is strictly monotonically increasing. If `current.Val <= previous.Val`, invalid immediately.

## Sub-problems

1. Tree node serialization -> `tree_codec.go` (`TreeFromSlice`, `TreeToSlice`), $O(N)$.
2. Range boundary recursive validator -> `boundary_validator.go` (`BoundaryValidator.Validate`), $O(N)$ time, $O(H)$ space.
3. In-order monotonic validator -> `in_order_validator.go` (`InOrderValidator.Validate`), $O(N)$ time, $O(H)$ space.
4. BST validator interface -> `bst_validator.go` (`BSTValidator`), abstraction for strategy pattern.
5. Entry point wiring judge API -> `validate_binary_search_tree.go` (`IsValidBST`), $O(N)$.

## Composition

```mermaid
flowchart TD
    Client["Client / Judge API"] --> Entry["IsValidBST (Entry Point)"]
    subgraph Validators["BST Validation Strategies"]
        Boundary["BoundaryValidator (Inherited Range Check)"]
        InOrder["InOrderValidator (Monotonic In-order Walk)"]
    end
    Entry --> Boundary
    Entry -.->|Alternative Strategy| InOrder
```

## Edge Cases

- Single node tree: valid `true`.
- Duplicate values (`[2,2,2]`): invalid `false` (keys must be strictly less/greater).
- Local satisfaction but ancestor violation (`[5,4,6,null,null,3,7]`): invalid `false` (3 is right of 4, but left of 5).
- Boundary values with 32-bit integer extrema: `-2147483648` and `2147483647` (requires pointers or 64-bit int bounds).
- Skewed valid BST (`1 -> 2 -> 3`): valid `true`.
