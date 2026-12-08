package graph

// Edge 代表圖中連接兩頂點的邊。
type Edge struct {
	from   *Node // 起點節點（Source Vertex）
	to     *Node // 終點節點（Destination Vertex）
	weight int   // 邊權重或路徑成本（Weight / Cost）
}

func NewEdge(from, to *Node, weight int) *Edge {
	return &Edge{
		from:   from,
		to:     to,
		weight: weight,
	}
}

func (e *Edge) Clone() *Edge {
	return NewEdge(e.from, e.to, e.weight)
}
