package main

import "fmt"

// Example_bipartiteMatching reuses the same Dinic solver: unit capacities plus a
// super source and super sink turn maximum matching into maximum flow.
func Example_bipartiteMatching() {
	solve := func(leftSize, rightSize int, matches [][]int) int {
		totalNodes := leftSize + rightSize + 2
		sourceNode := 0
		sinkNode := totalNodes - 1

		dinic := NewDinic(totalNodes)
		for i := 0; i < leftSize; i++ {
			dinic.AddEdge(sourceNode, 1+i, 1)
		}
		for j := 0; j < rightSize; j++ {
			dinic.AddEdge(1+leftSize+j, sinkNode, 1)
		}
		for _, matchPair := range matches {
			dinic.AddEdge(1+matchPair[0], 1+leftSize+matchPair[1], 1)
		}
		return dinic.MaxFlow(sourceNode, sinkNode)
	}

	fmt.Println("three pairs:", solve(3, 3, [][]int{{0, 0}, {0, 1}, {1, 1}, {2, 2}}))
	fmt.Println("shared bottleneck:", solve(3, 3, [][]int{{0, 0}, {1, 0}, {2, 0}}))
	// Output:
	// three pairs: 3
	// shared bottleneck: 1
}
