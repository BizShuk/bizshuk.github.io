package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates Bitmask + Row-by-Row DP on Sturdy Brick Wall (LC-2184).
func Example_integration() {
	fmt.Println("h=2, w=3, [1,2]:", BuildWall(2, 3, []int{1, 2}))
	fmt.Println("h=1, w=1, [5]:", BuildWall(1, 1, []int{5}))
	fmt.Println("h=1, w=3, [1,2]:", BuildWall(1, 3, []int{1, 2}))
	fmt.Println("h=3, w=3, [3]:", BuildWall(3, 3, []int{3}))
	fmt.Println("h=3, w=3, [1,2]:", BuildWall(3, 3, []int{1, 2}))
	fmt.Println("single row w=3, [1,2]:", CountSingleRow(3, []int{1, 2}))
	fmt.Println("single row w=4, [1,2]:", CountSingleRow(4, []int{1, 2}))
	fmt.Println("single row w=1, [5]:", CountSingleRow(1, []int{5}))

	// Output:
	// h=2, w=3, [1,2]: 2
	// h=1, w=1, [5]: 0
	// h=1, w=3, [1,2]: 3
	// h=3, w=3, [3]: 1
	// h=3, w=3, [1,2]: 2
	// single row w=3, [1,2]: 3
	// single row w=4, [1,2]: 5
	// single row w=1, [5]: 0
}
