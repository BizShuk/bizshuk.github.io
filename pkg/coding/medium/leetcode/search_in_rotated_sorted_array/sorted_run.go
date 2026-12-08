package main

// SortedRun [Sorted Run Binary Search] is an ascending window [lo, hi] of a larger slice; indices are absolute.
type SortedRun struct {
	arr    []int
	lo, hi int
}

// NewSortedRun wraps arr[lo..hi]; lo > hi means an empty run.
func NewSortedRun(arr []int, lo, hi int) *SortedRun {
	return &SortedRun{arr: arr, lo: lo, hi: hi}
}

// Covers [Sorted Run Binary Search] reports whether target falls within the run's value range.
func (run *SortedRun) Covers(target int) bool {
	return run.lo <= run.hi && run.arr[run.lo] <= target && target <= run.arr[run.hi]
}

// Find [Sorted Run Binary Search] returns the absolute index of target in the run, or -1.
func (run *SortedRun) Find(target int) int {
	lo, hi := run.lo, run.hi
	for lo <= hi {
		mid := lo + (hi-lo)/2
		switch {
		case run.arr[mid] == target:
			return mid
		case run.arr[mid] < target:
			lo = mid + 1
		default:
			hi = mid - 1
		}
	}
	return -1
}
