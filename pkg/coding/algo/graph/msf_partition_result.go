package graph

// MSFPartitionResult 封裝最小生成森林分割為 K 個群集的切割結果。
type MSFPartitionResult[V comparable, W NumericWeight] struct {
	ComponentCount     int
	CutEdges           []WeightedEdge[V, W]
	RemainingEdges     []WeightedEdge[V, W]
	MaxRemainingWeight W
	MinCutWeight       W
}
