package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates Hash-Map DP on Frog Jump (LC 403).
func Example_integration() {
	fmt.Println("[0,1,3,5,6,8,12,17]:", CanCross([]int{0, 1, 3, 5, 6, 8, 12, 17}))
	fmt.Println("[0,1,2,3,4,8,9,11]:", CanCross([]int{0, 1, 2, 3, 4, 8, 9, 11}))
	fmt.Println("[0,1,2,3,4,6,7] (non-dominating jumps):", CanCross([]int{0, 1, 2, 3, 4, 6, 7}))

	// Output:
	// [0,1,3,5,6,8,12,17]: true
	// [0,1,2,3,4,8,9,11]: false
	// [0,1,2,3,4,6,7] (non-dominating jumps): true
}
