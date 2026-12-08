package main

import "sort"

// MultisetIntersector [Multiset Frequency Intersection] computes multiset intersections sorted in descending order.
type MultisetIntersector struct{}

// NewMultisetIntersector constructs a MultisetIntersector.
func NewMultisetIntersector() *MultisetIntersector {
	return &MultisetIntersector{}
}

// BuildFrequencyMap [Frequency Counting] counts occurrences of each age in sampleAges.
func (m *MultisetIntersector) BuildFrequencyMap(sampleAges []int) map[int]int {
	freq := make(map[int]int, len(sampleAges))
	for i := 0; i < len(sampleAges); i++ {
		freq[sampleAges[i]]++
	}
	return freq
}

// IntersectDescending [Multiset Frequency Intersection] returns the multiset intersection sorted from largest to smallest.
func (m *MultisetIntersector) IntersectDescending(volcanicAges []int, nonVolcanicAges []int) []int {
	// [Frequency Counting]
	freq := m.BuildFrequencyMap(volcanicAges)
	intersection := make([]int, 0)
	// [Multiset Matching]
	for i := 0; i < len(nonVolcanicAges); i++ {
		age := nonVolcanicAges[i]
		if freq[age] > 0 {
			intersection = append(intersection, age)
			freq[age]--
		}
	}
	// [Descending Sort]
	sort.Slice(intersection, func(leftIdx, rightIdx int) bool {
		return intersection[leftIdx] > intersection[rightIdx]
	})
	return intersection
}
