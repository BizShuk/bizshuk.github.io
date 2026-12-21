package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates Patience Sorting + Binary Search and DP on Longest Increasing Subsequence.
func Example_integration() {
	fmt.Println("[10,9,2,5,3,7,101,18]:", LengthOfLIS([]int{10, 9, 2, 5, 3, 7, 101, 18}))
	fmt.Println("[0,1,0,3,2,3]:", LengthOfLIS([]int{0, 1, 0, 3, 2, 3}))
	fmt.Println("[7,7,7,7,7,7,7]:", LengthOfLIS([]int{7, 7, 7, 7, 7, 7, 7}))
	fmt.Println("[2,3,4,1,5] (DP):", LengthOfLISDP([]int{2, 3, 4, 1, 5}))

	// Output:
	// [10,9,2,5,3,7,101,18]: 4
	// [0,1,0,3,2,3]: 4
	// [7,7,7,7,7,7,7]: 1
	// [2,3,4,1,5] (DP): 4
}
