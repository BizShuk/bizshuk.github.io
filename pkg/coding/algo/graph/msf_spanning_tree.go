package graph

// SpanningTree 表示最小生成森林中的單一連通樹組件。
type SpanningTree[V comparable, W NumericWeight] struct {
	Root        V
	Vertices    []V
	Edges       []WeightedEdge[V, W]
	TotalWeight W
}

// VertexCount 回傳本樹組件所涵蓋的頂點數量。
func (tree *SpanningTree[V, W]) VertexCount() int {
	return len(tree.Vertices)
}

// EdgeCount 回傳本樹組件所包含的樹邊數量。
func (tree *SpanningTree[V, W]) EdgeCount() int {
	return len(tree.Edges)
}
