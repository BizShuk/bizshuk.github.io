package graph

// WeightedNeighbor 表示帶權重的鄰接頂點與邊權重。
type WeightedNeighbor[V comparable, W NumericWeight] struct {
	Vertex V
	Weight W
}
