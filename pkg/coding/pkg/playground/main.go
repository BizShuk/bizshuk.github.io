package main

import (
	"fmt"

	"coding/pkg/playground/heap"
	"coding/pkg/playground/slice"
)

func main() {
	fmt.Println("=== Heap Examples ===")
	heap.ExampleMaxHeap()
	heap.ExampleMinHeap()

	fmt.Println("\n=== Slice Sort Examples ===")
	slice.ExampleSortAscending()
	slice.ExampleSortDescending()
	slice.ExampleSlicesSort()
}
