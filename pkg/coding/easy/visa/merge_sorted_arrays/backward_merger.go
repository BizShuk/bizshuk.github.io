package main

// BackwardMerger [Backward In-Place Merge] executes in-place linear-time merging from the rear of the slice.
type BackwardMerger struct{}

// NewBackwardMerger creates a merger instance.
func NewBackwardMerger() *BackwardMerger {
	return &BackwardMerger{}
}

// Merge [Backward In-Place Merge] merges secondarySlice into primarySlice in-place in non-decreasing order.
func (merger *BackwardMerger) Merge(
	primarySlice []int,
	primaryCount int,
	secondarySlice []int,
	secondaryCount int,
) {
	primaryReadIndex := primaryCount - 1
	secondaryReadIndex := secondaryCount - 1
	writeIndex := primaryCount + secondaryCount - 1

	// [Backward Dual-Cursor Merge]
	for primaryReadIndex >= 0 && secondaryReadIndex >= 0 {
		if primarySlice[primaryReadIndex] > secondarySlice[secondaryReadIndex] {
			primarySlice[writeIndex] = primarySlice[primaryReadIndex]
			primaryReadIndex--
		} else {
			primarySlice[writeIndex] = secondarySlice[secondaryReadIndex]
			secondaryReadIndex--
		}
		writeIndex--
	}

	// [Remaining Secondary Copy]
	for secondaryReadIndex >= 0 {
		primarySlice[writeIndex] = secondarySlice[secondaryReadIndex]
		secondaryReadIndex--
		writeIndex--
	}
}
