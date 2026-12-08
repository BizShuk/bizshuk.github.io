package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates incremental expansion steps.
func Example_integration() {
	initialGrid := [][]int{
		{1, 0, 0, 0, 2},
		{0, 0, 0, 0, 0},
		{0, 0, 0, 0, 0},
	}

	rowCount := len(initialGrid)
	columnCount := len(initialGrid[0])
	boundary := NewGridBoundary(rowCount, columnCount)
	expander := NewColorExpander(boundary)

	fmt.Println("Initial Grid:")
	for _, row := range initialGrid {
		fmt.Println(row)
	}

	// Step 1: Single step expansion
	stepOneGrid, stepOneChanged := expander.StepExpansion(initialGrid)
	fmt.Printf("Step 1 (Changed: %t):\n", stepOneChanged)
	for _, row := range stepOneGrid {
		fmt.Println(row)
	}

	// Output:
	// Initial Grid:
	// [1 0 0 2]
	// [0 0 0 0]
	// [0 0 0 0]
	// Step 1 (Changed: true):
	// [1 1 2 2]
	// [1 0 0 2]
	// [0 0 0 0]
}
