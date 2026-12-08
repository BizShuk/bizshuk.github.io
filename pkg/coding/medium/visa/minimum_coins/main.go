package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates direct usage of CoinChangeSolver.
func Example_integration() {
	solver := NewCoinChangeSolver()
	fmt.Printf("Solver alone ([1, 2, 5], 11): %d\n", solver.Solve([]int{1, 2, 5}, 11))
	fmt.Printf("Solver alone ([1, 3, 4], 6): %d\n", solver.Solve([]int{1, 3, 4}, 6))
	// Output:
	// Solver alone ([1, 2, 5], 11): 3
	// Solver alone ([1, 3, 4], 6): 2
}
