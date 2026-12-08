package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates direct usage of PalindromeExpander and ManacherSolver.
func Example_integration() {
	expander := NewPalindromeExpander()
	manacher := NewManacherSolver()

	fmt.Printf("Expander alone ('cbbd'): %s\n", expander.FindLongest("cbbd"))
	fmt.Printf("Expander alone ('racecar'): %s\n", expander.FindLongest("racecar"))
	fmt.Printf("Manacher alone ('babad'): %s\n", manacher.FindLongest("babad"))
	fmt.Printf("Manacher alone ('cbbd'): %s\n", manacher.FindLongest("cbbd"))
	// Output:
	// Expander alone ('cbbd'): bb
	// Expander alone ('racecar'): racecar
	// Manacher alone ('babad'): bab
	// Manacher alone ('cbbd'): bb
}
