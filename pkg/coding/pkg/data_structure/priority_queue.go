package data_structure

import "container/heap"

type pqInternal[T any] struct {
	items []T
	less  func(elementA, elementB T) bool
}

func (internal pqInternal[T]) Len() int {
	return len(internal.items)
}

func (internal pqInternal[T]) Less(indexA, indexB int) bool {
	return internal.less(internal.items[indexA], internal.items[indexB])
}

func (internal pqInternal[T]) Swap(indexA, indexB int) {
	internal.items[indexA], internal.items[indexB] = internal.items[indexB], internal.items[indexA]
}

func (internal *pqInternal[T]) Push(element any) {
	internal.items = append(internal.items, element.(T))
}

func (internal *pqInternal[T]) Pop() any {
	oldItems := internal.items
	itemCount := len(oldItems)
	lastItem := oldItems[itemCount-1]
	internal.items = oldItems[0 : itemCount-1]
	return lastItem
}

// PriorityQueue is a generic priority queue powered by container/heap with a custom comparator.
type PriorityQueue[T any] struct {
	internal pqInternal[T]
}

// NewPriorityQueue constructs an empty PriorityQueue with the given comparator less function.
func NewPriorityQueue[T any](less func(elementA, elementB T) bool) *PriorityQueue[T] {
	queue := &PriorityQueue[T]{
		internal: pqInternal[T]{
			items: make([]T, 0),
			less:  less,
		},
	}
	heap.Init(&queue.internal)
	return queue
}

// Len returns the current number of elements in the queue.
func (queue *PriorityQueue[T]) Len() int {
	return queue.internal.Len()
}

// Push inserts an item into the priority queue in O(log N).
func (queue *PriorityQueue[T]) Push(item T) {
	heap.Push(&queue.internal, item)
}

// Pop extracts the highest priority item from the queue in O(log N).
func (queue *PriorityQueue[T]) Pop() T {
	return heap.Pop(&queue.internal).(T)
}

// Peek returns the top item without removing it, or (zero, false) if empty.
func (queue *PriorityQueue[T]) Peek() (T, bool) {
	// 佇列為空時回傳型別零值與 false
	if len(queue.internal.items) == 0 {
		var zeroValue T
		return zeroValue, false
	}
	return queue.internal.items[0], true
}
