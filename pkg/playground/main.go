package main

import (
	"fmt"

	"playground/heap"
	"playground/pipeline"
	"playground/slice"
)

func main() {
	fmt.Println("=== Heap Examples ===")
	heap.ExampleMaxHeap()
	heap.ExampleMinHeap()

	fmt.Println("\n=== Slice Sort Examples ===")
	slice.ExampleSortAscending()
	slice.ExampleSortDescending()
	slice.ExampleSlicesSort()

	fmt.Println("\n=== Pipeline Examples (go-fluxus) ===")
	// pipeline.ExampleSlug()
	// pipeline.ExampleTextVariants()
	// pipeline.ExampleOrderTotal()
	// pipeline.ExampleWordLengths()
	// pipeline.ExampleParseNumbers()
	// pipeline.ExampleBatchSums()
	// pipeline.ExampleRetryFlaky()
	// pipeline.ExampleSlowQuery()
	// pipeline.ExampleThrottledSend()
	// pipeline.ExampleCircuitRecovery()
	pipeline.ExampleYAMLFlows()
}
