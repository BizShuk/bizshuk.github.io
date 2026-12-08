package main

import "fmt"

// Example_integration demonstrates credit pool initialization, extraction, and decaying replenishment.
func Example_integration() {
	creditLines := []int{10, 10, 10, 10, 10}

	// Direct CreditPool component demonstration
	pool := NewCreditPool(creditLines)
	firstMax := pool.ExtractMax()
	decayedFirst := (firstMax + 2) / 3
	pool.Replenish(decayedFirst)

	fmt.Printf("Initial pool extraction: popped %d, replenished with %d\n", firstMax, decayedFirst)

	// Output:
	// Initial pool extraction: popped 10, replenished with 4
}
