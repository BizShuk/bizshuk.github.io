package main

import "container/heap"

// worstFirstHeap is a min-heap where the weakest candidate in the current top-K
// sits at index 0 (lowest Total, or equal Total with largest Symbol).
type worstFirstHeap []SymbolNotional

func (h worstFirstHeap) Len() int           { return len(h) }
func (h worstFirstHeap) Less(i, j int) bool { return betterThan(h[j], h[i]) }
func (h worstFirstHeap) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *worstFirstHeap) Push(x any)        { *h = append(*h, x.(SymbolNotional)) }
func (h *worstFirstHeap) Pop() any {
	old := *h
	n := len(old)
	item := old[n-1]
	*h = old[:n-1]
	return item
}

// TopKNotionalHeap [Streaming Parse + Group-By + Min-Heap Top-K] maintains a
// bounded heap of size k so selection stays O(G log K) when k << G.
//
// Time: O(N + G log K), Space: O(N + G + K).
func TopKNotionalHeap(rawCSV string, k int) []SymbolNotional {
	return selectTopK(rawCSV, k, func(symbols map[string]SymbolNotional, k int) []SymbolNotional {
		h := make(worstFirstHeap, 0, k)
		heap.Init(&h)

		for _, cand := range symbols {
			if h.Len() < k {
				heap.Push(&h, cand)
			} else if betterThan(cand, h[0]) {
				heap.Pop(&h)
				heap.Push(&h, cand)
			}
		}

		res := make([]SymbolNotional, h.Len())
		for i := len(res) - 1; i >= 0; i-- {
			res[i] = heap.Pop(&h).(SymbolNotional)
		}
		return res
	})
}
