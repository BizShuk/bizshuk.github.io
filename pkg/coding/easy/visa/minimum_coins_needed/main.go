package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates how the DenominationCalculator directly
// answers change requests.
func Example_integration() {
	calculator := NewDenominationCalculator(10)
	fmt.Printf("Calculator alone (53): %d\n", calculator.CalculateMinimumCoins(53))
	fmt.Printf("Calculator alone (100): %d\n", calculator.CalculateMinimumCoins(100))
	// Output:
	// Calculator alone (53): 3
	// Calculator alone (100): 0
}
