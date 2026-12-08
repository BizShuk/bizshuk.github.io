package quest

// serverLoad 是某台伺服器在某一時刻的負載快照；version 落後於該伺服器目前版本的快照視為過期（Lazy Deletion）。
type serverLoad struct {
	serverID int
	version  int
	load     int
	natives  int // 尚留在本機處理、可再轉出的專屬請求數
}

// loadHeap 以注入的比較函式實作 container/heap 介面，讓最大堆與最小堆共用同一份快照型別。
type loadHeap struct {
	items []serverLoad
	less  func(a, b serverLoad) bool
}

func (h loadHeap) Len() int           { return len(h.items) }
func (h loadHeap) Less(i, j int) bool { return h.less(h.items[i], h.items[j]) }
func (h loadHeap) Swap(i, j int)      { h.items[i], h.items[j] = h.items[j], h.items[i] }

func (h *loadHeap) Push(item any) {
	h.items = append(h.items, item.(serverLoad))
}

func (h *loadHeap) Pop() any {
	last := len(h.items) - 1
	popped := h.items[last]
	h.items = h.items[:last]
	return popped
}
