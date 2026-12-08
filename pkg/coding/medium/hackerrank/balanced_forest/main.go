package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration runs the full pipeline: subtree sums, the two cuts, and
// the cheapest node that makes the three components equal.
func Example_integration() {
	fmt.Println("cheapest added node:", BalancedForest([]int{1, 2, 2, 1, 1}, [][]int{{1, 2}, {1, 3}, {3, 5}, {1, 4}}))
	fmt.Println("already balanced:", BalancedForest([]int{5, 5, 5}, [][]int{{1, 2}, {1, 3}}))
	fmt.Println("impossible:", BalancedForest([]int{1, 3, 5}, [][]int{{1, 2}, {1, 3}}))
	// Output:
	// cheapest added node: 2
	// already balanced: 0
	// impossible: -1
}
