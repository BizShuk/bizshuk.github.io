package main

// SinglePassCollector [Boundary Collection] keeps two fixed-size ordered windows while scanning once.
type SinglePassCollector struct{}

// NewSinglePassCollector creates a SinglePassCollector.
func NewSinglePassCollector() *SinglePassCollector {
	return &SinglePassCollector{}
}

// Collect [Boundary Collection] requires len(nums) >= boundarySize.
func (c *SinglePassCollector) Collect(nums []int) (smallest [boundarySize]int, largest [boundarySize]int) {
	// [Window Initialization]
	copy(smallest[:], nums[:boundarySize])
	copy(largest[:], nums[:boundarySize])
	insertionSort(smallest[:])
	insertionSort(largest[:])
	for _, value := range nums[boundarySize:] {
		if value < smallest[boundarySize-1] {
			// [Smallest Boundary Maintenance] replace the current 4th smallest and bubble value left into place
			slot := boundarySize - 1
			for slot > 0 && smallest[slot-1] > value {
				smallest[slot] = smallest[slot-1]
				slot--
			}
			smallest[slot] = value
		}
		if value > largest[0] {
			// [Largest Boundary Maintenance] replace the current 4th largest and bubble value right into place
			slot := 0
			for slot < boundarySize-1 && largest[slot+1] < value {
				largest[slot] = largest[slot+1]
				slot++
			}
			largest[slot] = value
		}
	}
	return smallest, largest
}

// [Boundary Sorting]
func insertionSort(values []int) {
	for i := 1; i < len(values); i++ {
		for j := i; j > 0 && values[j-1] > values[j]; j-- {
			values[j-1], values[j] = values[j], values[j-1]
		}
	}
}
