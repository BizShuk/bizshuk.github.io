package main

import "fmt"

// Example_integration demonstrates calculating the minimum operations for alternating parity.
func Example_integration() {
	stream := []int{4, 6, 8}

	// 1. Show individual division costs for target parities
	opsEven, _ := CountDivisionsToParity(stream[1], 0) // 6 to even: 0
	opsOdd, _ := CountDivisionsToParity(stream[1], 1)  // 6 to odd: 1 (6/2=3)

	fmt.Printf("Element 6 to even: %d ops, to odd: %d ops\n", opsEven, opsOdd)

	// Output:
	// Element 6 to even: 0 ops, to odd: 1 ops
}
