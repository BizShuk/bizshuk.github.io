package main

import "container/heap"

// MaxIntHeap [Credit Max-Heap] implements heap.Interface for a max-heap of integers.
type MaxIntHeap []int

func (h MaxIntHeap) Len() int           { return len(h) }
func (h MaxIntHeap) Less(i, j int) bool { return h[i] > h[j] } // Max-heap: highest value at root
func (h MaxIntHeap) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }

func (h *MaxIntHeap) Push(x any) {
	*h = append(*h, x.(int))
}

func (h *MaxIntHeap) Pop() any {
	old := *h
	n := len(old)
	x := old[n-1]
	*h = old[0 : n-1]
	return x
}

// CreditPool [Credit Max-Heap] encapsulates dynamic max-heap operations for credit facility selection.
type CreditPool struct {
	elements MaxIntHeap
}

// NewCreditPool [Heapify Initialization] initializes and heapifies a CreditPool from an initial slice of credit lines in O(N).
func NewCreditPool(nums []int) *CreditPool {
	pool := &CreditPool{
		elements: make(MaxIntHeap, len(nums)),
	}
	copy(pool.elements, nums)
	heap.Init(&pool.elements)
	return pool
}

// ExtractMax [Credit Max-Heap] pops and returns the highest credit line available.
func (cp *CreditPool) ExtractMax() int {
	return heap.Pop(&cp.elements).(int)
}

// Replenish [Credit Max-Heap] reinserts a decayed credit amount back into the pool.
func (cp *CreditPool) Replenish(value int) {
	heap.Push(&cp.elements, value)
}

// Len [Credit Max-Heap] returns the number of active credit lines in the pool.
func (cp *CreditPool) Len() int {
	return cp.elements.Len()
}
