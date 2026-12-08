package graph

// SecondMSTResult 封裝次小生成樹（Second MST）與邊替換資訊之求解結果。
type SecondMSTResult[V comparable, W NumericWeight] struct {
	edges            []WeightedEdge[V, W]
	totalWeight      W
	addedEdge        WeightedEdge[V, W]
	removedEdge      WeightedEdge[V, W]
	weightDifference W
	found            bool
}

// Edges 回傳次小生成樹的所有邊複本。
func (result *SecondMSTResult[V, W]) Edges() []WeightedEdge[V, W] {
	copiedEdges := make([]WeightedEdge[V, W], len(result.edges))
	copy(copiedEdges, result.edges)
	return copiedEdges
}

// TotalWeight 回傳次小生成樹的邊權重總和。
func (result *SecondMSTResult[V, W]) TotalWeight() W {
	return result.totalWeight
}

// AddedEdge 回傳為構成次小生成樹而引入之非樹邊。
func (result *SecondMSTResult[V, W]) AddedEdge() WeightedEdge[V, W] {
	return result.addedEdge
}

// RemovedEdge 回傳為消除環路而自原 MST 移除之樹邊。
func (result *SecondMSTResult[V, W]) RemovedEdge() WeightedEdge[V, W] {
	return result.removedEdge
}

// WeightDifference 回傳相較於最優 MST 之權重增加量。
func (result *SecondMSTResult[V, W]) WeightDifference() W {
	return result.weightDifference
}

// Found 回報是否存在有效的次小生成樹。
func (result *SecondMSTResult[V, W]) Found() bool {
	return result.found
}
