package heap

import (
	"container/heap"
	"fmt"
)

// ExampleMaxHeap 展示 MaxHeap 的初始化與彈出流程
func ExampleMaxHeap() {
	maxH := &MaxHeap{1, 2, 3, 4, 5, 6}
	heap.Init(maxH)

	fmt.Println("MaxHeap elements (pop descending):")
	for maxH.Len() > 0 {
		val := heap.Pop(maxH).(int)
		fmt.Printf("%d ", val)
	}
	fmt.Println()
}

// ExampleMinHeap 展示 MinHeap 的初始化與彈出流程
func ExampleMinHeap() {
	minH := &MinHeap{1, 2, 3, 4, 5, 6}
	heap.Init(minH)

	fmt.Println("MinHeap elements (pop ascending):")
	for minH.Len() > 0 {
		val := heap.Pop(minH).(int)
		fmt.Printf("%d ", val)
	}
	fmt.Println()
}
