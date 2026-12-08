package main

import ds "coding/pkg/data_structure/binary_tree"

// BSTValidator [BST Validation Strategy] defines the contract for validating binary search trees.
type BSTValidator interface {
	Validate(root *ds.TreeNode[int]) bool
}
