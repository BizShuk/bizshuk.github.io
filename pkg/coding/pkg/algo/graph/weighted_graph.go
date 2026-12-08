package graph

// NumericWeight 定義能作為邊權重的數值型別約束。
type NumericWeight interface {
	~int | ~int8 | ~int16 | ~int32 | ~int64 |
		~uint | ~uint8 | ~uint16 | ~uint32 | ~uint64 |
		~float32 | ~float64
}

// WeightedGraph 實作帶權重之泛型圖資料結構（支援有向加權圖與無向加權圖）。
//
// 資料結構核心概念（High-Level Explanation）：
//  1. 加權鄰接表：使用 map[V][]WeightedNeighbor[V, W] 記錄頂點及其相鄰邊與權重。
//  2. 邊去重管理：在無向圖模式下，Edges() 透過頂點全域索引映射（Vertex Indexing）進行規範化收集，
//     確保每條無向邊僅回傳一次，方便 Kruskal、Borůvka 等演算法直接調用。
//
// 空間複雜度：O(V + E)。
type WeightedGraph[V comparable, W NumericWeight] struct {
	isDirected    bool
	vertices      []V
	vertexSet     map[V]struct{}
	adjacencyList map[V][]WeightedNeighbor[V, W]
}

// NewWeightedGraph creates an empty weighted graph with the specified directionality.
func NewWeightedGraph[V comparable, W NumericWeight](isDirected bool) *WeightedGraph[V, W] {
	return &WeightedGraph[V, W]{
		isDirected:    isDirected,
		vertices:      make([]V, 0),
		vertexSet:     make(map[V]struct{}),
		adjacencyList: make(map[V][]WeightedNeighbor[V, W]),
	}
}

// NewDirectedWeightedGraph creates a new empty directed weighted graph.
func NewDirectedWeightedGraph[V comparable, W NumericWeight]() *WeightedGraph[V, W] {
	return NewWeightedGraph[V, W](true)
}

// NewUndirectedWeightedGraph creates a new empty undirected weighted graph.
func NewUndirectedWeightedGraph[V comparable, W NumericWeight]() *WeightedGraph[V, W] {
	return NewWeightedGraph[V, W](false)
}

// IsDirected reports whether the weighted graph is directed.
func (graph *WeightedGraph[V, W]) IsDirected() bool {
	return graph.isDirected
}

// AddVertex registers a vertex in the weighted graph.
func (graph *WeightedGraph[V, W]) AddVertex(vertex V) {
	if _, exists := graph.vertexSet[vertex]; !exists {
		graph.vertexSet[vertex] = struct{}{}
		graph.vertices = append(graph.vertices, vertex)
		graph.adjacencyList[vertex] = make([]WeightedNeighbor[V, W], 0)
	}
}

// AddEdge connects sourceVertex to destinationVertex with the specified weight.
// For undirected graphs, it automatically adds the reverse edge.
func (graph *WeightedGraph[V, W]) AddEdge(sourceVertex, destinationVertex V, weight W) {
	graph.AddVertex(sourceVertex)
	graph.AddVertex(destinationVertex)

	graph.adjacencyList[sourceVertex] = append(graph.adjacencyList[sourceVertex], WeightedNeighbor[V, W]{
		Vertex: destinationVertex,
		Weight: weight,
	})

	if !graph.isDirected {
		graph.adjacencyList[destinationVertex] = append(graph.adjacencyList[destinationVertex], WeightedNeighbor[V, W]{
			Vertex: sourceVertex,
			Weight: weight,
		})
	}
}

// AddUndirectedEdge adds an undirected edge with the specified weight between vertexA and vertexB.
func (graph *WeightedGraph[V, W]) AddUndirectedEdge(vertexA, vertexB V, weight W) {
	graph.AddVertex(vertexA)
	graph.AddVertex(vertexB)

	graph.adjacencyList[vertexA] = append(graph.adjacencyList[vertexA], WeightedNeighbor[V, W]{
		Vertex: vertexB,
		Weight: weight,
	})
	graph.adjacencyList[vertexB] = append(graph.adjacencyList[vertexB], WeightedNeighbor[V, W]{
		Vertex: vertexA,
		Weight: weight,
	})
}

// HasVertex reports whether vertex is present in the graph.
func (graph *WeightedGraph[V, W]) HasVertex(vertex V) bool {
	_, exists := graph.vertexSet[vertex]
	return exists
}

// Vertices returns a copy of all vertices registered in the weighted graph.
func (graph *WeightedGraph[V, W]) Vertices() []V {
	copiedVertices := make([]V, len(graph.vertices))
	copy(copiedVertices, graph.vertices)
	return copiedVertices
}

// Neighbors returns a copy of outgoing adjacent neighbors and edge weights from vertex.
func (graph *WeightedGraph[V, W]) Neighbors(vertex V) []WeightedNeighbor[V, W] {
	neighbors, exists := graph.adjacencyList[vertex]
	if !exists {
		return nil
	}
	copiedNeighbors := make([]WeightedNeighbor[V, W], len(neighbors))
	copy(copiedNeighbors, neighbors)
	return copiedNeighbors
}

// VertexCount returns the total number of vertices in the graph.
func (graph *WeightedGraph[V, W]) VertexCount() int {
	return len(graph.vertices)
}

// EdgeCount returns the total number of edges in the graph.
func (graph *WeightedGraph[V, W]) EdgeCount() int {
	totalEdges := 0
	for _, neighbors := range graph.adjacencyList {
		totalEdges += len(neighbors)
	}
	if !graph.isDirected {
		return totalEdges / 2
	}
	return totalEdges
}

// Edges returns all unique edges in the graph.
// For undirected graphs, each edge is returned once.
func (graph *WeightedGraph[V, W]) Edges() []WeightedEdge[V, W] {
	edges := make([]WeightedEdge[V, W], 0)
	if graph.isDirected {
		for _, sourceVertex := range graph.vertices {
			for _, neighbor := range graph.adjacencyList[sourceVertex] {
				edges = append(edges, WeightedEdge[V, W]{
					Source:      sourceVertex,
					Destination: neighbor.Vertex,
					Weight:      neighbor.Weight,
				})
			}
		}
		return edges
	}

	vertexIndex := make(map[V]int, len(graph.vertices))
	for index, vertex := range graph.vertices {
		vertexIndex[vertex] = index
	}

	for _, sourceVertex := range graph.vertices {
		sourceIndex := vertexIndex[sourceVertex]
		for _, neighbor := range graph.adjacencyList[sourceVertex] {
			destinationIndex := vertexIndex[neighbor.Vertex]
			if sourceIndex <= destinationIndex {
				edges = append(edges, WeightedEdge[V, W]{
					Source:      sourceVertex,
					Destination: neighbor.Vertex,
					Weight:      neighbor.Weight,
				})
			}
		}
	}
	return edges
}
