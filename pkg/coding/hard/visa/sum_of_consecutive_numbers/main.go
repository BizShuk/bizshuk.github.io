package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates direct usage of ConsecutiveSequenceFactorizer.
func Example_integration() {
	factorizer := NewConsecutiveSequenceFactorizer()
	fmt.Printf("Factorizer alone (targetSum=5): %d\n", factorizer.CountWays(5))
	fmt.Printf("Factorizer alone (targetSum=9): %d\n", factorizer.CountWays(9))
	// Output:
	// Factorizer alone (targetSum=5): 2
	// Factorizer alone (targetSum=9): 3
}
