package main

import ds "coding/pkg/data_structure/binary_tree"

// BFSScanner [Level-Order BFS Depth] computes maximum depth using breadth-first level-order queue traversal.
type BFSScanner struct{}

// NewBFSScanner creates an instance of BFSScanner.
func NewBFSScanner() *BFSScanner {
	return &BFSScanner{}
}

// MaxDepth [Level-Order BFS Depth] computes the height of the binary tree via level-by-level queue traversal.
func (scanner *BFSScanner) MaxDepth(root *ds.TreeNode[int]) int {
	if root == nil {
		return 0
	}

	queue := []*ds.TreeNode[int]{root}
	currentDepth := 0

	// [Level-Order Frontier Expansion]
	for len(queue) > 0 {
		levelSize := len(queue)
		currentDepth++

		for levelIndex := 0; levelIndex < levelSize; levelIndex++ {
			currentNode := queue[0]
			queue = queue[1:]

			// [Child Node Enqueue]
			if currentNode.Left != nil {
				queue = append(queue, currentNode.Left)
			}
			if currentNode.Right != nil {
				queue = append(queue, currentNode.Right)
			}
		}
	}

	return currentDepth
}
