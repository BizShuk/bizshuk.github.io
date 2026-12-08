package main

import "fmt"

// Example_maxFlow builds the Dinic network by hand and computes max flow using
// level BFS plus blocking-flow DFS.
func Example_maxFlow() {
	edges := [][]int{{0, 1, 10}, {0, 2, 10}, {1, 2, 2}, {1, 3, 4}, {2, 3, 9}}

	d := NewDinic(4)
	for _, e := range edges {
		d.AddEdge(e[0], e[1], e[2])
	}
	fmt.Println("Dinic.MaxFlow:", d.MaxFlow(0, 3))
	// Output:
	// Dinic.MaxFlow: 13
}
