package graph

// DFSResult encapsulates traversal order, paths, cycle detection, and topological sorting.
type DFSResult[V comparable] struct {
	startVertex    V
	visitedOrder   []V
	visitedSet     map[V]bool
	predecessorMap map[V]V
	finishOrder    []V
	hasCycle       bool
	isDirected     bool
}

// Order returns the order of vertices visited during the traversal.
func (result *DFSResult[V]) Order() []V {
	copiedOrder := make([]V, len(result.visitedOrder))
	copy(copiedOrder, result.visitedOrder)
	return copiedOrder
}

// HasPathTo reports whether a path exists from the start vertex to targetVertex.
func (result *DFSResult[V]) HasPathTo(targetVertex V) bool {
	return result.visitedSet[targetVertex]
}

// PathTo reconstructs a path discovered by DFS from the start vertex to targetVertex.
func (result *DFSResult[V]) PathTo(targetVertex V) ([]V, bool) {
	if !result.HasPathTo(targetVertex) {
		return nil, false
	}

	reconstructedPath := make([]V, 0)
	for currentVertex := targetVertex; currentVertex != result.startVertex; currentVertex = result.predecessorMap[currentVertex] {
		reconstructedPath = append(reconstructedPath, currentVertex)
	}
	reconstructedPath = append(reconstructedPath, result.startVertex)

	// Reverse slice
	leftIndex := 0
	rightIndex := len(reconstructedPath) - 1
	for leftIndex < rightIndex {
		reconstructedPath[leftIndex], reconstructedPath[rightIndex] = reconstructedPath[rightIndex], reconstructedPath[leftIndex]
		leftIndex++
		rightIndex--
	}

	return reconstructedPath, true
}

// HasCycle reports whether a cycle was detected during traversal.
func (result *DFSResult[V]) HasCycle() bool {
	return result.hasCycle
}

// TopologicalSort returns a valid topological ordering of vertices if the graph is a directed acyclic graph (DAG).
// Returns nil and false if the graph contains a cycle or is undirected.
func (result *DFSResult[V]) TopologicalSort() ([]V, bool) {
	if !result.isDirected || result.hasCycle {
		return nil, false
	}

	// Reverse of post-order (finishOrder)
	topologicalOrder := make([]V, len(result.finishOrder))
	totalVertices := len(result.finishOrder)
	for index, vertex := range result.finishOrder {
		topologicalOrder[totalVertices-1-index] = vertex
	}

	return topologicalOrder, true
}
