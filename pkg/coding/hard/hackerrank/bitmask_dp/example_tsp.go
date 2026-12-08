package main

import "fmt"

// Example_tsp runs the subset DP whose state keeps the last city: the mask says
// which cities are visited, the second index says where the tour currently ends.
func Example_tsp() {
	dist := [][]int{
		{0, 10, 15, 20},
		{10, 0, 35, 25},
		{15, 35, 0, 30},
		{20, 25, 30, 0},
	}
	fmt.Println("TSP tour cost:", TSP(dist))
	fmt.Println("single city:", TSP([][]int{{0}}))
	// Output:
	// TSP tour cost: 80
	// single city: 0
}
