package main

import "container/heap"

// IntMaxHeap [Reserve Max-Heap] implements heap.Interface for a max-heap of integers.
type IntMaxHeap []int

func (h IntMaxHeap) Len() int           { return len(h) }
func (h IntMaxHeap) Less(i, j int) bool { return h[i] > h[j] } // Max-heap: largest at root
func (h IntMaxHeap) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }

func (h *IntMaxHeap) Push(x any) {
	*h = append(*h, x.(int))
}

func (h *IntMaxHeap) Pop() any {
	old := *h
	n := len(old)
	x := old[n-1]
	*h = old[0 : n-1]
	return x
}

// RelayHeap [Reserve Max-Heap] wraps a max-heap priority queue for station reserve liquidity/fuel.
type RelayHeap struct {
	elements IntMaxHeap
}

// NewRelayHeap initializes an empty RelayHeap.
func NewRelayHeap() *RelayHeap {
	rh := &RelayHeap{
		elements: make(IntMaxHeap, 0),
	}
	heap.Init(&rh.elements)
	return rh
}

// Push [Reserve Max-Heap] adds a reserve amount to the heap.
func (rh *RelayHeap) Push(fuel int) {
	heap.Push(&rh.elements, fuel)
}

// Pop [Reserve Max-Heap] extracts the largest reserve amount.
func (rh *RelayHeap) Pop() int {
	return heap.Pop(&rh.elements).(int)
}

// Len [Reserve Max-Heap] returns the count of available reserves in the heap.
func (rh *RelayHeap) Len() int {
	return rh.elements.Len()
}
