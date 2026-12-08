package data_structure

import "cmp"

// MinHeap is a generic min-heap for ordered types (numbers, strings).
type MinHeap[T cmp.Ordered] struct {
	queue *PriorityQueue[T]
}

// NewMinHeap creates an empty MinHeap.
func NewMinHeap[T cmp.Ordered]() *MinHeap[T] {
	return &MinHeap[T]{
		queue: NewPriorityQueue(func(elementA, elementB T) bool {
			return cmp.Less(elementA, elementB)
		}),
	}
}

// Len returns the number of elements in the heap.
func (heap *MinHeap[T]) Len() int {
	return heap.queue.Len()
}

// Push inserts an element into the min-heap.
func (heap *MinHeap[T]) Push(element T) {
	heap.queue.Push(element)
}

// Pop extracts and returns the minimum element from the heap.
func (heap *MinHeap[T]) Pop() T {
	return heap.queue.Pop()
}

// Peek returns the minimum element without removing it.
func (heap *MinHeap[T]) Peek() (T, bool) {
	return heap.queue.Peek()
}
