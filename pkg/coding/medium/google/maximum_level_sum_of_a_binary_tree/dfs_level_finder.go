package main

import (
	"math"

	ds "coding/pkg/data_structure/binary_tree"
)

// DFSLevelFinder [Level Sum Maximization] computes the maximum level sum by accumulating per-depth totals via DFS.
type DFSLevelFinder struct{}

// NewDFSLevelFinder creates a DFSLevelFinder.
func NewDFSLevelFinder() *DFSLevelFinder {
	return &DFSLevelFinder{}
}

// MaxLevelSum [Level Sum Maximization] returns the smallest 1-indexed level with the maximum sum, or 0 for a nil root.
func (f *DFSLevelFinder) MaxLevelSum(root *ds.TreeNode[int]) int {
	if root == nil {
		return 0
	}

	var levelSums []int
	var accumulate func(node *ds.TreeNode[int], depth int)
	accumulate = func(node *ds.TreeNode[int], depth int) {
		if node == nil {
			return
		}
		if depth > len(levelSums) {
			levelSums = append(levelSums, 0)
		}
		levelSums[depth-1] += node.Val
		accumulate(node.Left, depth+1)
		accumulate(node.Right, depth+1)
	}

	// [Depth-Indexed Sum Accumulation]
	accumulate(root, 1)

	// [Maximum Level Tie-Breaking]
	maxSum := math.MinInt
	bestLevel := 1
	for levelIdx, sum := range levelSums {
		if sum > maxSum {
			maxSum = sum
			bestLevel = levelIdx + 1
		}
	}
	return bestLevel
}
