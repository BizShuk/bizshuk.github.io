package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates minimizing maximum latency under different regional partition quotas.
func Example_integration() {
	nodeCount := 5
	networkEdges := [][]int{
		{0, 1, 10},
		{1, 2, 25},
		{2, 3, 15},
		{3, 4, 30},
		{0, 4, 40},
		{1, 3, 20},
	}

	partitioner := NewRegionPartitioner(nodeCount, networkEdges)
	fmt.Printf("Registered %d nodes, %d edges, Max Latency: %d\n",
		nodeCount, len(networkEdges), partitioner.MaximumLatency())

	// Output:
	// Registered 5 nodes, 6 edges, Max Latency: 40
}
