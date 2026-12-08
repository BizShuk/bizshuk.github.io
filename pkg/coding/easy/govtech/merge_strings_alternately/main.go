package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates AlternatingMerger.
func Example_integration() {
	merger := NewAlternatingMerger()
	fmt.Printf("Equal length: %s\n", merger.Merge("abc", "pqr"))
	fmt.Printf("Different length: %s\n", merger.Merge("ab", "pqrs"))
	// Output:
	// Equal length: apbqcr
	// Different length: apbqrs
}
