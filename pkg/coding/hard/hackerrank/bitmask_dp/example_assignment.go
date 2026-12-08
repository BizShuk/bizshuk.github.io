package main

import "fmt"

// Example_assignment runs the same subset DP without the "last city" index:
// worker i is decided at layer i, so the used-job mask alone is the state.
func Example_assignment() {
	cost := [][]int{
		{9, 2, 7},
		{6, 4, 3},
		{5, 8, 1},
	}
	fmt.Println("assignment cost:", MinCostAssignment(cost))
	fmt.Println("two by two:", MinCostAssignment([][]int{{10, 5}, {3, 8}}))
	// Output:
	// assignment cost: 9
	// two by two: 8
}
