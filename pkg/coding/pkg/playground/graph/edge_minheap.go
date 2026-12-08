package graph

// MinHeap 實作基於邊權重的最小堆積（Min-Heap），符合 container/heap 介面。
type MinHeap []*Edge

func (s MinHeap) Len() int           { return len(s) }
func (s MinHeap) Less(i, j int) bool { return s[i].weight < s[j].weight }
func (s MinHeap) Swap(i, j int)      { s[i], s[j] = s[j], s[i] }

func (s *MinHeap) Push(x any) {
	*s = append(*s, x.(*Edge))
}

func (s *MinHeap) Pop() any {
	old := *s
	n := len(old)
	popped := old[n-1]
	old[n-1] = nil // 釋放底層陣列對 *Edge 的參照，避免記憶體滯留
	*s = old[0 : n-1]
	return popped
}
