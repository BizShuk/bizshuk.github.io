package main

import ds "coding/pkg/data_structure/binary_tree"

// QueueInverter [Iterative BFS Inversion] swaps child pointers iteratively using a FIFO queue.
type QueueInverter struct{}

// NewQueueInverter creates an instance of QueueInverter.
func NewQueueInverter() *QueueInverter {
	return &QueueInverter{}
}

// Invert [Iterative BFS Inversion] inverts the binary tree rooted at root using level-order iteration.
func (inverter *QueueInverter) Invert(root *ds.TreeNode[int]) *ds.TreeNode[int] {
	if root == nil {
		return nil
	}

	queue := []*ds.TreeNode[int]{root}

	for len(queue) > 0 {
		currentNode := queue[0]
		queue = queue[1:]

		// [Pointer Swap]
		currentNode.Left, currentNode.Right = currentNode.Right, currentNode.Left

		// [Level-Order Enqueue]
		if currentNode.Left != nil {
			queue = append(queue, currentNode.Left)
		}
		if currentNode.Right != nil {
			queue = append(queue, currentNode.Right)
		}
	}

	return root
}
