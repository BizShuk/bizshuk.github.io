package main

import ds "coding/pkg/data_structure/binary_tree"

// TreeFromSlice [Tree Serialization] builds a binary tree from level-order slice where nil represents absent nodes.
func TreeFromSlice(values []*int) *ds.TreeNode[int] {
	return ds.TreeFromLevelOrder(values)
}

// TreeToSlice [Tree Serialization] serializes a binary tree into a level-order slice.
func TreeToSlice(root *ds.TreeNode[int]) []*int {
	return root.ToLevelOrder()
}

// FindNodeByVal [Target Node Lookup] traverses the tree and returns the node with targetVal, or nil if not found.
func FindNodeByVal(root *ds.TreeNode[int], targetVal int) *ds.TreeNode[int] {
	if root == nil {
		return nil
	}
	if root.Val == targetVal {
		return root
	}
	leftFound := FindNodeByVal(root.Left, targetVal)
	if leftFound != nil {
		return leftFound
	}
	return FindNodeByVal(root.Right, targetVal)
}

// IntPtr is a helper function to create pointer to int literal.
func IntPtr(val int) *int {
	return &val
}
