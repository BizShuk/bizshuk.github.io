package data_structure

import "cmp"

// MaxHeap is a generic max-heap for ordered types (numbers, strings).
type MaxHeap[T cmp.Ordered] struct {
	queue *PriorityQueue[T]
}

// NewMaxHeap creates an empty MaxHeap.
func NewMaxHeap[T cmp.Ordered]() *MaxHeap[T] {
	return &MaxHeap[T]{
		queue: NewPriorityQueue(func(elementA, elementB T) bool {
			return cmp.Less(elementB, elementA)
		}),
	}
}

// Len returns the number of elements in the heap.
func (heap *MaxHeap[T]) Len() int {
	return heap.queue.Len()
}

// Push inserts an element into the max-heap.
func (heap *MaxHeap[T]) Push(element T) {
	heap.queue.Push(element)
}

// Pop extracts and returns the maximum element from the heap.
func (heap *MaxHeap[T]) Pop() T {
	return heap.queue.Pop()
}

// Peek returns the maximum element without removing it.
func (heap *MaxHeap[T]) Peek() (T, bool) {
	return heap.queue.Peek()
}
