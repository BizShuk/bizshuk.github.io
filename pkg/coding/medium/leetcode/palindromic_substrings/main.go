package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration expands one odd and one even centre by hand, then lets
// CenterSweep walk all 2n-1 centres.
func Example_integration() {
	expander := NewExpander("aaa")
	fmt.Println("odd centre at 1:", expander.Count(1, 1))
	fmt.Println("even centre at 0,1:", expander.Count(0, 1))

	fmt.Println("CenterSweep.Total(aaa):", NewCenterSweep("aaa").Total())
	// Output:
	// odd centre at 1: 2
	// even centre at 0,1: 1
	// CenterSweep.Total(aaa): 6
}
