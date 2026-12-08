package graph

// Graph 實作無權重之泛型圖資料結構（支援有向圖與無向圖）。
//
// 資料結構核心概念（High-Level Explanation）：
// 1. 鄰接表表達（Adjacency List）：使用 map[V][]V 記錄每個頂點之鄰接節點清單，兼具靈活拓撲與記憶體效能。
// 2. 泛型頂點（Generic Vertices）：頂點型別 V 為任意 comparable 型別（支援 int, string, 自定義 struct）。
// 3. 方向性控制：無向圖在建立邊時自動補建反向邊，並在度數與邊數計算上維持一致性。
// 空間複雜度：O(V + E)。
type Graph[V comparable] struct {
	isDirected    bool
	vertices      []V
	vertexSet     map[V]struct{}
	adjacencyList map[V][]V
}

// NewGraph creates an empty Graph with the specified directionality.
func NewGraph[V comparable](isDirected bool) *Graph[V] {
	return &Graph[V]{
		isDirected:    isDirected,
		vertices:      make([]V, 0),
		vertexSet:     make(map[V]struct{}),
		adjacencyList: make(map[V][]V),
	}
}

// NewDirectedGraph creates a new empty directed graph.
func NewDirectedGraph[V comparable]() *Graph[V] {
	return NewGraph[V](true)
}

// NewUndirectedGraph creates a new empty undirected graph.
func NewUndirectedGraph[V comparable]() *Graph[V] {
	return NewGraph[V](false)
}

// IsDirected reports whether the graph is directed.
func (graph *Graph[V]) IsDirected() bool {
	return graph.isDirected
}

// AddVertex registers a vertex in the graph if it is not already present.
func (graph *Graph[V]) AddVertex(vertex V) {
	if _, exists := graph.vertexSet[vertex]; !exists {
		graph.vertexSet[vertex] = struct{}{}
		graph.vertices = append(graph.vertices, vertex)
		graph.adjacencyList[vertex] = make([]V, 0)
	}
}

// AddEdge connects sourceVertex to destinationVertex.
// For undirected graphs, it automatically adds the reverse edge.
func (graph *Graph[V]) AddEdge(sourceVertex, destinationVertex V) {
	graph.AddVertex(sourceVertex)
	graph.AddVertex(destinationVertex)

	graph.adjacencyList[sourceVertex] = append(graph.adjacencyList[sourceVertex], destinationVertex)
	if !graph.isDirected {
		graph.adjacencyList[destinationVertex] = append(graph.adjacencyList[destinationVertex], sourceVertex)
	}
}

// AddUndirectedEdge adds an undirected edge between vertexA and vertexB.
func (graph *Graph[V]) AddUndirectedEdge(vertexA, vertexB V) {
	graph.AddVertex(vertexA)
	graph.AddVertex(vertexB)

	graph.adjacencyList[vertexA] = append(graph.adjacencyList[vertexA], vertexB)
	graph.adjacencyList[vertexB] = append(graph.adjacencyList[vertexB], vertexA)
}

// HasVertex reports whether the specified vertex belongs to the graph.
func (graph *Graph[V]) HasVertex(vertex V) bool {
	_, exists := graph.vertexSet[vertex]
	return exists
}

// HasEdge reports whether a directed edge exists from sourceVertex to destinationVertex.
func (graph *Graph[V]) HasEdge(sourceVertex, destinationVertex V) bool {
	neighbors, exists := graph.adjacencyList[sourceVertex]
	if !exists {
		return false
	}
	for _, neighbor := range neighbors {
		if neighbor == destinationVertex {
			return true
		}
	}
	return false
}

// Vertices returns a copy of all vertices registered in the graph.
func (graph *Graph[V]) Vertices() []V {
	copiedVertices := make([]V, len(graph.vertices))
	copy(copiedVertices, graph.vertices)
	return copiedVertices
}

// Neighbors returns a slice of outgoing adjacent vertices from vertex.
func (graph *Graph[V]) Neighbors(vertex V) []V {
	neighbors, exists := graph.adjacencyList[vertex]
	if !exists {
		return nil
	}
	copiedNeighbors := make([]V, len(neighbors))
	copy(copiedNeighbors, neighbors)
	return copiedNeighbors
}

// VertexCount returns the total number of vertices in the graph.
func (graph *Graph[V]) VertexCount() int {
	return len(graph.vertices)
}

// EdgeCount returns the total number of edges in the graph.
func (graph *Graph[V]) EdgeCount() int {
	totalEdges := 0
	for _, neighbors := range graph.adjacencyList {
		totalEdges += len(neighbors)
	}
	if !graph.isDirected {
		return totalEdges / 2
	}
	return totalEdges
}

// OutDegree returns the number of outgoing edges from vertex.
func (graph *Graph[V]) OutDegree(vertex V) int {
	return len(graph.adjacencyList[vertex])
}

// InDegree calculates the number of incoming edges directed into vertex.
func (graph *Graph[V]) InDegree(vertex V) int {
	if !graph.HasVertex(vertex) {
		return 0
	}
	if !graph.isDirected {
		return len(graph.adjacencyList[vertex])
	}
	incomingCount := 0
	for _, neighbors := range graph.adjacencyList {
		for _, neighbor := range neighbors {
			if neighbor == vertex {
				incomingCount++
			}
		}
	}
	return incomingCount
}
