package main

// Graph is any unweighted graph that can list a node's neighbours.
type Graph interface {
	Neighbors(node string) []string
}

// ShortestPath [BFS Shortest Path] finds hop counts in an unweighted graph with BFS.
type ShortestPath struct {
	graph Graph
}

// NewShortestPath binds the search to a graph.
func NewShortestPath(graph Graph) *ShortestPath {
	return &ShortestPath{graph: graph}
}

// Distance [BFS Shortest Path] returns the fewest edges from sourceNode to destNode, or -1 if unreachable.
func (shortestPath *ShortestPath) Distance(sourceNode, destNode string) int {
	visited := map[string]bool{sourceNode: true}
	frontier := []string{sourceNode}
	// [Level-Order Frontier Expansion]
	for depth := 0; len(frontier) > 0; depth++ {
		var nextFrontier []string
		for _, node := range frontier {
			if node == destNode {
				return depth
			}
			// [Wildcard Word Graph]
			for _, neighbor := range shortestPath.graph.Neighbors(node) {
				if !visited[neighbor] {
					visited[neighbor] = true
					nextFrontier = append(nextFrontier, neighbor)
				}
			}
		}
		frontier = nextFrontier
	}
	return -1
}
