package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration runs the connected-components sweep and the per-component
// choice: one library plus (size-1) roads, or a library in every city.
func Example_integration() {
	fmt.Println("roads cheaper:", RoadsAndLibraries(3, 2, 1, [][]int{{1, 2}, {3, 1}, {2, 3}}))
	fmt.Println("libraries cheaper:", RoadsAndLibraries(6, 2, 5, [][]int{{1, 3}, {3, 4}, {2, 4}, {1, 2}, {2, 3}, {5, 6}}))
	fmt.Println("two components:", RoadsAndLibraries(5, 6, 1, [][]int{{1, 2}, {1, 3}, {4, 5}}))
	// Output:
	// roads cheaper: 4
	// libraries cheaper: 12
	// two components: 15
}
