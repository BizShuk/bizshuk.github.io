package main

import "fmt"

// Example_modulo demonstrates ModuloPairCounter.
func Example_modulo() {
	counter := NewModuloPairCounter()
	nums := []int{30, 20, 150, 100, 40}
	fmt.Printf("Modulo counter (divisor 60): %d\n", counter.Count(nums, 60))
	// Output:
	// Modulo counter (divisor 60): 3
}
