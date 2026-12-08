package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration runs Dijkstra over the adjacency list and the heap: the
// duplicate edge is resolved by the relaxation, unreachable nodes stay -1.
func Example_integration() {
	fmt.Println("distances from 1:", ShortestReach(4, [][]int{{1, 2, 24}, {1, 4, 20}, {3, 1, 3}, {4, 3, 12}}, 1))
	fmt.Println("duplicate edge and unreachable:", ShortestReach(5, [][]int{{1, 2, 10}, {1, 2, 5}, {2, 3, 15}}, 1))
	fmt.Println("no edges:", ShortestReach(3, [][]int{}, 2))
	// Output:
	// distances from 1: [24 3 15]
	// duplicate edge and unreachable: [5 20 -1 -1]
	// no edges: [-1 -1]
}
