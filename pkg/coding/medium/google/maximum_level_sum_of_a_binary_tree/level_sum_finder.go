package main

import (
	ds "coding/pkg/data_structure"
)

// LevelSumFinder [Level Sum Maximization] defines a strategy for finding the 1-indexed level with the maximum node sum.
type LevelSumFinder interface {
	MaxLevelSum(root *ds.TreeNode[int]) int
}
