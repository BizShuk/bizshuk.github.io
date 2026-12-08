package main

import ds "coding/pkg/data_structure/binary_tree"

// PostOrderFinder [LCA Resolution] finds LCA using divide-and-conquer DFS post-order traversal.
type PostOrderFinder struct{}

// NewPostOrderFinder creates an instance of PostOrderFinder.
func NewPostOrderFinder() *PostOrderFinder {
	return &PostOrderFinder{}
}

// FindLCA [LCA Resolution] returns the LCA of nodeP and nodeQ in the tree rooted at root.
func (finder *PostOrderFinder) FindLCA(root, nodeP, nodeQ *ds.TreeNode[int]) *ds.TreeNode[int] {
	if root == nil || root == nodeP || root == nodeQ {
		return root
	}

	// [Post-Order Subtree Search]
	leftSubtreeLCA := finder.FindLCA(root.Left, nodeP, nodeQ)
	rightSubtreeLCA := finder.FindLCA(root.Right, nodeP, nodeQ)

	// [Split-Node LCA Check]
	if leftSubtreeLCA != nil && rightSubtreeLCA != nil {
		return root
	}

	if leftSubtreeLCA != nil {
		return leftSubtreeLCA
	}
	return rightSubtreeLCA
}
