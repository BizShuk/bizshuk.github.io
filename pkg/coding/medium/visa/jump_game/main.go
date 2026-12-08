package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates direct usage of ReachabilityTracker.
func Example_integration() {
	tracker := NewReachabilityTracker()
	fmt.Printf("Tracker alone ([2,3,1,1,4]): %t\n", tracker.CanReachDestination([]int{2, 3, 1, 1, 4}))
	fmt.Printf("Tracker alone ([3,2,1,0,4]): %t\n", tracker.CanReachDestination([]int{3, 2, 1, 0, 4}))
	// Output:
	// Tracker alone ([2,3,1,1,4]): true
	// Tracker alone ([3,2,1,0,4]): false
}
