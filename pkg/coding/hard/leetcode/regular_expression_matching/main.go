package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates 2D bottom-up DP matching for Regular Expression Matching.
func Example_integration() {
	fmt.Println("aa vs a:", IsMatch("aa", "a"))
	fmt.Println("aa vs a*:", IsMatch("aa", "a*"))
	fmt.Println("ab vs .*:", IsMatch("ab", ".*"))
	fmt.Println("aab vs c*a*b:", IsMatch("aab", "c*a*b"))
	fmt.Println("ab vs .*c:", IsMatch("ab", ".*c"))

	// Output:
	// aa vs a: false
	// aa vs a*: true
	// ab vs .*: true
	// aab vs c*a*b: true
	// ab vs .*c: false
}
