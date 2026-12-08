package main

// Search [Pivot-Split Target Search] returns the index of target in the rotated ascending array nums, or -1.
func Search(nums []int, target int) int {
	// [Binary Search Rotation Pivot]
	pivotIndex := NewRotationPivot(nums).Index()
	// [Sorted Run Binary Search]
	for _, run := range []*SortedRun{
		NewSortedRun(nums, pivotIndex, len(nums)-1),
		NewSortedRun(nums, 0, pivotIndex-1),
	} {
		if run.Covers(target) {
			return run.Find(target)
		}
	}
	return -1
}
