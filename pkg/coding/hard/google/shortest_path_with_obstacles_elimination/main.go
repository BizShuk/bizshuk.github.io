package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates GridNavigator, StatePruner, and ObstacleBFSSolver.
func Example_integration() {
	grid := [][]int{
		{0, 0, 0},
		{1, 1, 0},
		{0, 0, 0},
		{0, 1, 1},
		{0, 0, 0},
	}

	navigator := NewGridNavigator(len(grid), len(grid[0]))
	nextStates := navigator.NextStates(grid, GridState{
		Row:                   0,
		Col:                   0,
		RemainingEliminations: 1,
		Steps:                 0,
	})
	fmt.Printf("Initial transitions from (0,0): %d\n", len(nextStates))

	pruner := NewStatePruner(len(grid), len(grid[0]))
	fmt.Printf("First visit (1,0) rem=0 allowed: %v\n", pruner.ShouldVisit(1, 0, 0))
	fmt.Printf("Dominated visit (1,0) rem=0 allowed: %v\n", pruner.ShouldVisit(1, 0, 0))

	solver := NewObstacleBFSSolver()
	fmt.Printf("ObstacleBFSSolver result (k=1): %d\n", solver.Solve(grid, 1))

	// Output:
	// Initial transitions from (0,0): 2
	// First visit (1,0) rem=0 allowed: true
	// Dominated visit (1,0) rem=0 allowed: false
	// ObstacleBFSSolver result (k=1): 6
}
