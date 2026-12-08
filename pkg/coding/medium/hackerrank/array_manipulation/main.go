package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration runs the difference array end to end: each query is two
// O(1) writes, and the answer is the peak of the running prefix sum.
func Example_integration() {
	fmt.Println("peak after three overlapping updates:", ArrayManipulation(5, [][]int{{1, 2, 100}, {2, 5, 100}, {3, 4, 100}}))
	fmt.Println("peak after one full-range update:", ArrayManipulation(100, [][]int{{1, 100, 50}}))
	fmt.Println("no queries:", ArrayManipulation(5, [][]int{}))
	// Output:
	// peak after three overlapping updates: 200
	// peak after one full-range update: 50
	// no queries: 0
}
