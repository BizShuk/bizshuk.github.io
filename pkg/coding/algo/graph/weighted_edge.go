package graph

// WeightedEdge 表示具起點、終點與數值權重的加權邊。
type WeightedEdge[V comparable, W NumericWeight] struct {
	Source      V
	Destination V
	Weight      W
}
