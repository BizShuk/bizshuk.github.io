package main

// boundarySize is how many extreme values on each side three removals can touch.
const boundarySize = 4

// BoundaryCollector [Boundary Collection] returns the boundarySize smallest and largest values, both in ascending order.
type BoundaryCollector interface {
	Collect(nums []int) (smallest [boundarySize]int, largest [boundarySize]int)
}
