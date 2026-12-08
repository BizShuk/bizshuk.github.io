package main

import (
	ds "coding/pkg/data_structure/binary_tree"
)

// LevelSumAnalyzer [Level Sum Maximization] delegates level-sum maximization to an injected LevelSumFinder strategy.
type LevelSumAnalyzer struct {
	finder LevelSumFinder
}

// NewLevelSumAnalyzer creates a LevelSumAnalyzer with the given LevelSumFinder.
func NewLevelSumAnalyzer(finder LevelSumFinder) *LevelSumAnalyzer {
	return &LevelSumAnalyzer{finder: finder}
}

// Analyze [Level Sum Maximization] returns the smallest 1-indexed level with the maximum node sum.
func (a *LevelSumAnalyzer) Analyze(root *ds.TreeNode[int]) int {
	// [Level Sum Maximization]
	return a.finder.MaxLevelSum(root)
}
