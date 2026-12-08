package main

import ds "coding/pkg/data_structure/binary_tree"

// RecursiveInverter [Recursive DFS Inversion] swaps child pointers using DFS post-order recursion.
type RecursiveInverter struct{}

// NewRecursiveInverter creates an instance of RecursiveInverter.
func NewRecursiveInverter() *RecursiveInverter {
	return &RecursiveInverter{}
}

// Invert [Recursive DFS Inversion] inverts the binary tree rooted at root in-place.
func (inverter *RecursiveInverter) Invert(root *ds.TreeNode[int]) *ds.TreeNode[int] {
	if root == nil {
		return nil
	}

	// [Subtree Recursion]
	leftInverted := inverter.Invert(root.Left)
	rightInverted := inverter.Invert(root.Right)

	// [Pointer Swap]
	root.Left = rightInverted
	root.Right = leftInverted

	return root
}
