package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates multi-source BFS wave propagation on Rotting Oranges.
func Example_integration() {
	reachableGrid := [][]int{
		{2, 1, 1},
		{1, 1, 0},
		{0, 1, 1},
	}
	unreachableGrid := [][]int{
		{2, 1, 1},
		{0, 1, 1},
		{1, 0, 1},
	}

	fmt.Println("Reachable minutes:", OrangesRotting(reachableGrid))
	fmt.Println("Unreachable minutes:", OrangesRotting(unreachableGrid))

	// Output:
	// Reachable minutes: 4
	// Unreachable minutes: -1
}
