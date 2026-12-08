package main

import ds "coding/pkg/data_structure/binary_tree"

// TreeFromSlice [Level-Order Codec] builds a binary tree from level-order slice where nil represents absent nodes.
func TreeFromSlice(values []*int) *ds.TreeNode[int] {
	return ds.TreeFromLevelOrder(values)
}

// TreeToSlice [Level-Order Codec] serializes a binary tree into a level-order slice.
func TreeToSlice(root *ds.TreeNode[int]) []*int {
	return root.ToLevelOrder()
}

// IntPtr is a helper function to create pointer to int literal.
func IntPtr(val int) *int {
	return &val
}
