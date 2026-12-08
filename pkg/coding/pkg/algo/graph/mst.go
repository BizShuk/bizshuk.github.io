package graph

// MSTResult 封裝最小生成樹（MST）或最小生成森林（MSF）的求解結果。
//
// 核心概念（High-Level Explanation）：
// 封裝所選取的生成樹邊集合、總權重、邊數，並提供 IsSpanningTree() 判斷該結果是否
// 構成涵蓋圖中全部節點的單一完整生成樹（連通圖），抑或是多棵分離的生成森林（非連通圖）。
type MSTResult[V comparable, W NumericWeight] struct {
	edges       []WeightedEdge[V, W]
	totalWeight W
	isSpanning  bool
}

// NewMSTResult constructs an MSTResult instance.
func NewMSTResult[V comparable, W NumericWeight](edges []WeightedEdge[V, W], totalWeight W, isSpanning bool) *MSTResult[V, W] {
	copiedEdges := make([]WeightedEdge[V, W], len(edges))
	copy(copiedEdges, edges)
	return &MSTResult[V, W]{
		edges:       copiedEdges,
		totalWeight: totalWeight,
		isSpanning:  isSpanning,
	}
}

// Edges returns a copy of all edges included in the minimum spanning tree or forest.
func (result *MSTResult[V, W]) Edges() []WeightedEdge[V, W] {
	copiedEdges := make([]WeightedEdge[V, W], len(result.edges))
	copy(copiedEdges, result.edges)
	return copiedEdges
}

// TotalWeight returns the sum of edge weights in the minimum spanning tree or forest.
func (result *MSTResult[V, W]) TotalWeight() W {
	return result.totalWeight
}

// IsSpanningTree reports whether the tree spans all vertices of the graph in a single connected component.
func (result *MSTResult[V, W]) IsSpanningTree() bool {
	return result.isSpanning
}

// EdgeCount returns the number of edges in the minimum spanning tree or forest.
func (result *MSTResult[V, W]) EdgeCount() int {
	return len(result.edges)
}
