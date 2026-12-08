package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates capacity halving and 0-1 knapsack optimization.
func Example_integration() {
	planner := NewArticleKnapsackPlanner()
	pages := []int{1, 4, 6, 3}
	values := []int{1, 4, 5, 3}
	fmt.Printf("Effective single-pass capacity for limit 10: %d\n", planner.EffectiveCapacity(10))
	fmt.Printf("MaximizeValue: %d\n", planner.MaximizeValue(pages, values, 10))
	// Output:
	// Effective single-pass capacity for limit 10: 5
	// MaximizeValue: 5
}
