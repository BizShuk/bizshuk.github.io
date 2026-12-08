package main

import (
	"math"

	ds "coding/pkg/data_structure/binary_tree"
)

// BFSLevelFinder [Level Sum Maximization] computes the maximum level sum using breadth-first level-order traversal.
type BFSLevelFinder struct{}

// NewBFSLevelFinder creates a BFSLevelFinder.
func NewBFSLevelFinder() *BFSLevelFinder {
	return &BFSLevelFinder{}
}

// MaxLevelSum [Level Sum Maximization] returns the smallest 1-indexed level with the maximum sum, or 0 for a nil root.
func (f *BFSLevelFinder) MaxLevelSum(root *ds.TreeNode[int]) int {
	if root == nil {
		return 0
	}

	queue := []*ds.TreeNode[int]{root}
	maxSum := math.MinInt
	bestLevel := 1
	currentLevel := 1

	// [Level-Order Batch Accumulation]
	for len(queue) > 0 {
		levelSize := len(queue)
		levelSum := 0

		for idx := 0; idx < levelSize; idx++ {
			currentNode := queue[0]
			queue = queue[1:]
			levelSum += currentNode.Val

			if currentNode.Left != nil {
				queue = append(queue, currentNode.Left)
			}
			if currentNode.Right != nil {
				queue = append(queue, currentNode.Right)
			}
		}

		// [Maximum Level Tie-Breaking] Strict '>' preserves the smallest level on ties.
		if levelSum > maxSum {
			maxSum = levelSum
			bestLevel = currentLevel
		}
		currentLevel++
	}

	return bestLevel
}
