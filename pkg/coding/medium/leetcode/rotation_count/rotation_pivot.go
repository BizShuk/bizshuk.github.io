package main

// RotationPivot [Binary Search Rotation Pivot] finds the index of the minimum in an ascending array of
// distinct values that has been rotated.
type RotationPivot struct {
	arr []int
}

func NewRotationPivot(arr []int) *RotationPivot {
	return &RotationPivot{arr: arr}
}

// Index [Binary Search Rotation Pivot] returns the position of the minimum, or 0 for an empty array.
// Invariant: the minimum stays inside [lowIndex, highIndex].
func (pivot *RotationPivot) Index() int {
	lowIndex, highIndex := 0, len(pivot.arr)-1
	// [Half-Interval Pivot Pruning]
	for lowIndex < highIndex {
		midIndex := lowIndex + (highIndex-lowIndex)/2
		if pivot.arr[midIndex] > pivot.arr[highIndex] {
			lowIndex = midIndex + 1 // midIndex is in the left (larger) run
		} else {
			highIndex = midIndex // midIndex is in the right run and may be the minimum
		}
	}
	return max(lowIndex, 0)
}
