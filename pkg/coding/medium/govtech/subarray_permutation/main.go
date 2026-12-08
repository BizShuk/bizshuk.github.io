package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates building position indices and evaluating all subarray lengths.
func Example_integration() {
	tracker := NewSpanTracker()
	perm := []int{4, 1, 3, 2}
	pos := tracker.BuildPositionIndex(perm)
	fmt.Printf("Position of 1: %d, Position of 2: %d\n", pos[1], pos[2])
	fmt.Printf("EvaluateAllLengths([4, 1, 3, 2]): %s\n", tracker.EvaluateAllLengths(perm))
	// Output:
	// Position of 1: 1, Position of 2: 3
	// EvaluateAllLengths([4, 1, 3, 2]): 1011
}
