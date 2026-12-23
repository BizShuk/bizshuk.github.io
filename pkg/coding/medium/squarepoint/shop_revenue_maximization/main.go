package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates Binary Search on Answer and Max-Heap on Shop Revenue Maximization.
func Example_integration() {
	fmt.Println("[2,3,5], m=4:", MaxRevenueBinarySearch([]int{2, 3, 5}, 4), MaxRevenueHeap([]int{2, 3, 5}, 4))
	fmt.Println("[2,3,5], m=5:", MaxRevenueBinarySearch([]int{2, 3, 5}, 5), MaxRevenueHeap([]int{2, 3, 5}, 5))
	fmt.Println("[1,2,4], m=4:", MaxRevenueBinarySearch([]int{1, 2, 4}, 4), MaxRevenueHeap([]int{1, 2, 4}, 4))

	// Output:
	// [2,3,5], m=4: 15 15
	// [2,3,5], m=5: 17 17
	// [1,2,4], m=4: 11 11
}
