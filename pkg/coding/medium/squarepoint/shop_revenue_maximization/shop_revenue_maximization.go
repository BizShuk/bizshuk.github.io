package main

import "container/heap"

// MaxRevenueBinarySearch [Binary Search on Answer + Trapezoid Sum] returns the
// maximum revenue from serving m customers when each sale of item i yields its
// current remaining quantity (which then decrements by 1).
//
// Core invariant:
//   - Binary search finds the smallest cutting threshold T in [0, max(quantity)]
//     such that countAbove(T) = sum(max(0, q - T)) <= m.
//   - Every unit strictly above T is sold: for each item q > T, its prices form
//     an arithmetic progression q, q-1, ..., T+1 whose sum is (q+T+1)*(q-T)/2.
//   - Any remaining (m - sold) sales must all occur at price T.
//
// Time: O(n log maxQ), Space: O(1).
func MaxRevenueBinarySearch(quantity []int, m int64) int64 {
	if len(quantity) == 0 || m <= 0 {
		return 0
	}

	var maxQ int64
	for _, q := range quantity {
		if int64(q) > maxQ {
			maxQ = int64(q)
		}
	}

	var lo, hi int64 = 0, maxQ
	for lo < hi {
		mid := lo + (hi-lo)/2
		var countAbove int64
		for _, q := range quantity {
			if int64(q) > mid {
				countAbove += int64(q) - mid
			}
		}
		if countAbove <= m {
			hi = mid
		} else {
			lo = mid + 1
		}
	}
	t := lo

	var rev, sold int64
	for _, q := range quantity {
		qv := int64(q)
		if qv > t {
			cnt := qv - t
			sold += cnt
			rev += (qv + t + 1) * cnt / 2
		}
	}

	if m > sold {
		rev += (m - sold) * t
	}
	return rev
}

type intMaxHeap []int

func (h intMaxHeap) Len() int           { return len(h) }
func (h intMaxHeap) Less(i, j int) bool { return h[i] > h[j] }
func (h intMaxHeap) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *intMaxHeap) Push(x any)        { *h = append(*h, x.(int)) }
func (h *intMaxHeap) Pop() any {
	old := *h
	n := len(old)
	x := old[n-1]
	*h = old[:n-1]
	return x
}

// MaxRevenueHeap [Max-Heap / Greedy] repeatedly pops the item with the highest
// remaining quantity, sells 1 unit, and pushes q-1 back if positive.
// Clear and intuitive when m is small; prefer MaxRevenueBinarySearch for large m.
//
// Time: O(n + m log n), Space: O(n).
func MaxRevenueHeap(quantity []int, m int64) int64 {
	if len(quantity) == 0 || m <= 0 {
		return 0
	}

	h := make(intMaxHeap, 0, len(quantity))
	for _, q := range quantity {
		if q > 0 {
			h = append(h, q)
		}
	}
	heap.Init(&h)

	var rev int64
	for i := int64(0); i < m && h.Len() > 0; i++ {
		top := heap.Pop(&h).(int)
		rev += int64(top)
		if top > 1 {
			heap.Push(&h, top-1)
		}
	}
	return rev
}
