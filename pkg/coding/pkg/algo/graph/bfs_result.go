package graph

// BFSResult encapsulates the traversal results and shortest path info computed by BFS.
type BFSResult[V comparable] struct {
	startVertex    V
	visitedOrder   []V
	distanceMap    map[V]int
	predecessorMap map[V]V
	visitedSet     map[V]bool
}

// StartVertex returns the origin vertex of the BFS traversal.
func (result *BFSResult[V]) StartVertex() V {
	return result.startVertex
}

// Order returns the order of vertices visited during the traversal.
func (result *BFSResult[V]) Order() []V {
	copiedOrder := make([]V, len(result.visitedOrder))
	copy(copiedOrder, result.visitedOrder)
	return copiedOrder
}

// HasPathTo reports whether a path exists from the start vertex to targetVertex.
func (result *BFSResult[V]) HasPathTo(targetVertex V) bool {
	return result.visitedSet[targetVertex]
}

// DistanceTo returns the unweighted shortest distance (hop count) to targetVertex.
func (result *BFSResult[V]) DistanceTo(targetVertex V) (int, bool) {
	distance, reachable := result.distanceMap[targetVertex]
	return distance, reachable
}

// PathTo reconstructs the shortest path from the start vertex to targetVertex.
// Returns an empty slice and false if targetVertex is unreachable.
func (result *BFSResult[V]) PathTo(targetVertex V) ([]V, bool) {
	if !result.HasPathTo(targetVertex) {
		return nil, false
	}

	reconstructedPath := make([]V, 0)
	for currentVertex := targetVertex; currentVertex != result.startVertex; currentVertex = result.predecessorMap[currentVertex] {
		reconstructedPath = append(reconstructedPath, currentVertex)
	}
	reconstructedPath = append(reconstructedPath, result.startVertex)

	// Reverse slice to obtain order from startVertex to targetVertex
	leftIndex := 0
	rightIndex := len(reconstructedPath) - 1
	for leftIndex < rightIndex {
		reconstructedPath[leftIndex], reconstructedPath[rightIndex] = reconstructedPath[rightIndex], reconstructedPath[leftIndex]
		leftIndex++
		rightIndex--
	}

	return reconstructedPath, true
}
