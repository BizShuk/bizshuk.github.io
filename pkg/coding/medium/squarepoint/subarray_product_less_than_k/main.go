package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates variable-size sliding window counting on Subarray Product Less Than K.
func Example_integration() {
	fmt.Println("[10,5,2,6], k=100:", NumSubarrayProductLessThanK([]int{10, 5, 2, 6}, 100))
	fmt.Println("[1,2,3], k=0:", NumSubarrayProductLessThanK([]int{1, 2, 3}, 0))
	fmt.Println("[1,1,1], k=2:", NumSubarrayProductLessThanK([]int{1, 1, 1}, 2))

	// Output:
	// [10,5,2,6], k=100: 8
	// [1,2,3], k=0: 0
	// [1,1,1], k=2: 6
}
