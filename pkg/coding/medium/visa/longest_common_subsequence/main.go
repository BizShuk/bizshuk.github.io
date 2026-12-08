package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates direct usage of LCSTableCalculator.
func Example_integration() {
	calculator := NewLCSTableCalculator()
	fmt.Printf("Calculator alone ('abcde', 'ace'): %d\n", calculator.Compute("abcde", "ace"))
	fmt.Printf("Calculator alone ('abc', 'def'): %d\n", calculator.Compute("abc", "def"))
	// Output:
	// Calculator alone ('abcde', 'ace'): 3
	// Calculator alone ('abc', 'def'): 0
}
