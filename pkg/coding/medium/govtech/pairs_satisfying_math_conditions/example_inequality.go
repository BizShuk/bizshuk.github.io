package main

import "fmt"

// Example_inequality demonstrates InequalityPairCounter.
func Example_inequality() {
	counter := NewInequalityPairCounter()
	nums := []int{-3, 1, 2, -5, 4}
	fmt.Printf("Inequality counter (limit 6): %d\n", counter.Count(nums, 6))
	// Output:
	// Inequality counter (limit 6): 3
}
