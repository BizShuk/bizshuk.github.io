package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates SequenceFactorizer.
func Example_integration() {
	factorizer := NewSequenceFactorizer()
	fmt.Printf("Factorizer(10): %d\n", factorizer.CountValidStarts(10))
	fmt.Printf("Factorizer(15): %d\n", factorizer.CountValidStarts(15))
	// Output:
	// Factorizer(10): 2
	// Factorizer(15): 4
}
