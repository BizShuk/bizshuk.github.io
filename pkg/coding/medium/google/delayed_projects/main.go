package main

import (
	"fmt"
)

func main() {
	Example_integration()
}

// Example_integration demonstrates graph construction, cycle detection, and BFS/DFS propagation.
func Example_integration() {
	projects := []string{"A", "B", "C", "D", "E"}
	dependencies := [][2]string{{"B", "A"}, {"C", "B"}, {"D", "A"}, {"E", "D"}}
	initialDelayed := []string{"B"}

	builder := NewDependencyGraphBuilder()
	depGraph := builder.Build(projects, dependencies, initialDelayed)

	detector := NewCycleDetector()
	fmt.Printf("Has cycle: %v\n", detector.HasCycle(depGraph))

	bfsResult := NewBFSPropagator().Propagate(depGraph, initialDelayed)
	fmt.Printf("BFS delayed: %v\n", bfsResult)

	dfsResult := NewDFSPropagator().Propagate(depGraph, initialDelayed)
	fmt.Printf("DFS delayed: %v\n", dfsResult)

	// Output:
	// Has cycle: false
	// BFS delayed: [B C]
	// DFS delayed: [B C]
}
