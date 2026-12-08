package main

import ds "coding/pkg/data_structure/binary_tree"

// QueueTraverser [Level-Order Traversal] extracts tree levels iteratively using a FIFO queue.
type QueueTraverser struct{}

// NewQueueTraverser creates an instance of QueueTraverser.
func NewQueueTraverser() *QueueTraverser {
	return &QueueTraverser{}
}

// Traverse [Level-Order Traversal] returns node values grouped by depth level using BFS.
func (traverser *QueueTraverser) Traverse(root *ds.TreeNode[int]) [][]int {
	if root == nil {
		return [][]int{}
	}

	var resultLevels [][]int
	nodeQueue := []*ds.TreeNode[int]{root}

	// [Queue BFS Level Batching]
	for len(nodeQueue) > 0 {
		levelSize := len(nodeQueue)
		currentLevelValues := make([]int, 0, levelSize)

		for nodeIndex := 0; nodeIndex < levelSize; nodeIndex++ {
			currentNode := nodeQueue[0]
			nodeQueue = nodeQueue[1:]

			currentLevelValues = append(currentLevelValues, currentNode.Val)

			if currentNode.Left != nil {
				nodeQueue = append(nodeQueue, currentNode.Left)
			}
			if currentNode.Right != nil {
				nodeQueue = append(nodeQueue, currentNode.Right)
			}
		}

		resultLevels = append(resultLevels, currentLevelValues)
	}

	return resultLevels
}
