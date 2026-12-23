package main

// orderHeap [Price-Time Priority Queue] orders resting orders by best price first
// (Max-Heap for bids, Min-Heap for asks) and earliest Seq first (FIFO) on price ties.
type orderHeap struct {
	items []*Order
	isBid bool
}

func (h orderHeap) Len() int { return len(h.items) }

func (h orderHeap) Less(i, j int) bool {
	a, b := h.items[i], h.items[j]
	if a.Price != b.Price {
		if h.isBid {
			return a.Price > b.Price // bids: highest price first (Max-Heap)
		}
		return a.Price < b.Price // asks: lowest price first (Min-Heap)
	}
	return a.Seq < b.Seq // price-time priority: earliest arrival first (FIFO)
}

func (h orderHeap) Swap(i, j int) { h.items[i], h.items[j] = h.items[j], h.items[i] }
func (h *orderHeap) Push(x any)   { h.items = append(h.items, x.(*Order)) }
func (h *orderHeap) Pop() any {
	old := h.items
	n := len(old)
	x := old[n-1]
	h.items = old[:n-1]
	return x
}
