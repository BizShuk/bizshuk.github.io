package main

import (
	"slices"

	ds "coding/pkg/data_structure/union_find"
)

// PairwiseGCDChecker [Pairwise GCD Oracle] is the naive baseline: union every index pair whose GCD exceeds 1.
type PairwiseGCDChecker struct{}

// NewPairwiseGCDChecker creates a PairwiseGCDChecker.
func NewPairwiseGCDChecker() *PairwiseGCDChecker {
	return &PairwiseGCDChecker{}
}

// CanSort [Pairwise GCD Oracle] reports sortability in O(N^2 log M); use only on small inputs.
func (p *PairwiseGCDChecker) CanSort(nums []int) bool {
	// [Pairwise GCD Union-Find]
	indexUnion := ds.NewUnionFind(len(nums))
	for i := 0; i < len(nums); i++ {
		for j := i + 1; j < len(nums); j++ {
			if greatestCommonDivisor(nums[i], nums[j]) > 1 {
				indexUnion.Union(i, j)
			}
		}
	}

	// [Component-Wise Grouping & Sorting] group values by component, sort each group's values, and place them back on that group's sorted indices
	groupedIndices := make(map[int][]int)
	for i := range nums {
		root := indexUnion.Find(i)
		groupedIndices[root] = append(groupedIndices[root], i)
	}
	arranged := make([]int, len(nums))
	for _, indices := range groupedIndices {
		groupValues := make([]int, len(indices))
		for i, index := range indices {
			groupValues[i] = nums[index]
		}
		slices.Sort(groupValues)
		for i, index := range indices {
			arranged[index] = groupValues[i]
		}
	}
	return slices.IsSorted(arranged)
}

// [Euclidean GCD]
func greatestCommonDivisor(valueA, valueB int) int {
	for valueB != 0 {
		valueA, valueB = valueB, valueA%valueB
	}
	return valueA
}
