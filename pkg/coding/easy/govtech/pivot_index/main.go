package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates computing total sum and locating the pivot index.
func Example_integration() {
	scanner := NewEquilibriumScanner()
	ledger := []int{1, 7, 3, 6, 5, 6}
	fmt.Printf("Total sum: %d\n", scanner.ComputeTotalSum(ledger))
	fmt.Printf("FindPivotIndex([1, 7, 3, 6, 5, 6]): %d\n", scanner.FindPivotIndex(ledger))
	fmt.Printf("FindPivotIndex([2, 1, -1]): %d\n", scanner.FindPivotIndex([]int{2, 1, -1}))
	// Output:
	// Total sum: 28
	// FindPivotIndex([1, 7, 3, 6, 5, 6]): 3
	// FindPivotIndex([2, 1, -1]): 0
}
