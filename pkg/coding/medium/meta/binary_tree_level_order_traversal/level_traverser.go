package main

import ds "coding/pkg/data_structure/binary_tree"

// LevelTraverser [Level-Order Traversal] defines the strategy interface for level-order tree traversal.
type LevelTraverser interface {
	Traverse(root *ds.TreeNode[int]) [][]int
}
