package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates direct usage of BackwardMerger.
func Example_integration() {
	standaloneBuffer := []int{4, 5, 0, 0}
	NewBackwardMerger().Merge(standaloneBuffer, 2, []int{1, 2}, 2)
	fmt.Printf("BackwardMerger alone: %v\n", standaloneBuffer)
	// Output:
	// BackwardMerger alone: [1 2 4 5]
}
