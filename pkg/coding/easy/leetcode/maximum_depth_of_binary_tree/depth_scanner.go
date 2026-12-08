package main

import ds "coding/pkg/data_structure/binary_tree"

// DepthScanner [Tree Depth Strategy] defines the contract for computing binary tree maximum depth.
type DepthScanner interface {
	MaxDepth(root *ds.TreeNode[int]) int
}

// DFSScanner [Post-Order DFS Depth] computes maximum depth using depth-first post-order recursion.
type DFSScanner struct{}

// NewDFSScanner creates an instance of DFSScanner.
func NewDFSScanner() *DFSScanner {
	return &DFSScanner{}
}

// MaxDepth [Post-Order DFS Depth] computes the height of the binary tree via post-order traversal.
func (scanner *DFSScanner) MaxDepth(root *ds.TreeNode[int]) int {
	if root == nil {
		return 0
	}

	// [Subtree Depth Recursion]
	leftDepth := scanner.MaxDepth(root.Left)
	rightDepth := scanner.MaxDepth(root.Right)

	// [Max Depth Combination]
	if leftDepth > rightDepth {
		return leftDepth + 1
	}
	return rightDepth + 1
}
