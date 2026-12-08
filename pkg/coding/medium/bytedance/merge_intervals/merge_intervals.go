package main

import "sort"

// Merge merges all overlapping intervals and returns non-overlapping intervals sorted by start.
func Merge(intervals [][]int) [][]int {
	if len(intervals) <= 1 {
		return intervals
	}

	sort.Slice(intervals, func(idxA, idxB int) bool {
		if intervals[idxA][0] == intervals[idxB][0] {
			return intervals[idxA][1] < intervals[idxB][1]
		}
		return intervals[idxA][0] < intervals[idxB][0]
	})

	merged := [][]int{{intervals[0][0], intervals[0][1]}}
	for idx := 1; idx < len(intervals); idx++ {
		current := intervals[idx]
		last := merged[len(merged)-1]
		if current[0] <= last[1] {
			if current[1] > last[1] {
				last[1] = current[1]
			}
		} else {
			merged = append(merged, []int{current[0], current[1]})
		}
	}
	return merged
}
