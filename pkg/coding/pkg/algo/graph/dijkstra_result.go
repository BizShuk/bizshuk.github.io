package graph

// DijkstraResult encapsulates shortest distances and paths discovered by Dijkstra's algorithm.
type DijkstraResult[V comparable, W NumericWeight] struct {
	startVertex    V
	distanceMap    map[V]W
	predecessorMap map[V]V
	visitedSet     map[V]bool
}

// HasPathTo reports whether a path exists from startVertex to targetVertex.
func (result *DijkstraResult[V, W]) HasPathTo(targetVertex V) bool {
	return result.visitedSet[targetVertex]
}

// DistanceTo returns the minimum accumulated distance to targetVertex.
func (result *DijkstraResult[V, W]) DistanceTo(targetVertex V) (W, bool) {
	distance, reachable := result.distanceMap[targetVertex]
	return distance, reachable
}

// PathTo reconstructs the shortest path from startVertex to targetVertex.
func (result *DijkstraResult[V, W]) PathTo(targetVertex V) ([]V, bool) {
	if !result.HasPathTo(targetVertex) {
		var emptyPath []V
		return emptyPath, false
	}

	reconstructedPath := make([]V, 0)
	for currentVertex := targetVertex; currentVertex != result.startVertex; currentVertex = result.predecessorMap[currentVertex] {
		reconstructedPath = append(reconstructedPath, currentVertex)
	}
	reconstructedPath = append(reconstructedPath, result.startVertex)

	leftIndex := 0
	rightIndex := len(reconstructedPath) - 1
	for leftIndex < rightIndex {
		reconstructedPath[leftIndex], reconstructedPath[rightIndex] = reconstructedPath[rightIndex], reconstructedPath[leftIndex]
		leftIndex++
		rightIndex--
	}

	return reconstructedPath, true
}
