package main

import "fmt"

// Example_integration demonstrates greedy route planning for cross-border settlement relays.
func Example_integration() {
	stations := [][]int{
		{10, 60},
		{20, 30},
		{30, 30},
		{60, 40},
	}

	// Direct RelayHeap component demonstration
	heapDemo := NewRelayHeap()
	for _, station := range stations {
		heapDemo.Push(station[1])
	}
	highestReserve := heapDemo.Pop()
	fmt.Printf("Highest single reserve available across all relays: %d\n", highestReserve)

	// Output:
	// Highest single reserve available across all relays: 60
}
