package main

import (
	"fmt"
	"slices"
)

func main() {
	Example_integration()
}

// Example_integration wires the two components: WordGraph answers "which words
// are one letter away", and ShortestPath BFSes over that answer.
func Example_integration() {
	words := []string{"hit", "hot", "dot", "dog", "cog"}

	graph := NewWordGraph(words)
	neighbors := graph.Neighbors("hot")
	slices.Sort(neighbors)
	fmt.Println("neighbours of hot:", neighbors)

	fmt.Println("ShortestPath hit->cog:", NewShortestPath(graph).Distance("hit", "cog"))
	// Output:
	// neighbours of hot: [dot hit]
	// ShortestPath hit->cog: 4
}
