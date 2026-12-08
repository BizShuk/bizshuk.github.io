package graph

// KahnTopologicalSort 實作卡恩拓撲排序演算法（Kahn's Topological Sort）。
//
// 演算法核心概念（High-Level Explanation）：
//  1. 入度統計（In-Degree Counting）：統計有向圖中所有節點的入度，並將所有入度為 0 的節點（無依賴）移入初始佇列。
//  2. 逐點移除依賴（Dependency Elimination）：從佇列中取出節點加入排序結果，並將其指向的所有鄰居頂點入度減 1；
//     若鄰居入度降為 0，則該鄰居依賴全數滿足，亦推入佇列。
//  3. 有向環偵測：若最終排出的節點數小於圖中總節點數，代表剩餘節點陷入循環依賴，圖中存在有向環。
//
// 時間複雜度：O(V + E)；空間複雜度 O(V)。
type KahnTopologicalSort[V comparable] struct{}

// NewKahnTopologicalSort creates a new KahnTopologicalSort runner.
func NewKahnTopologicalSort[V comparable]() *KahnTopologicalSort[V] {
	return &KahnTopologicalSort[V]{}
}

// Sort computes a topological ordering of vertices for graph.
// Returns the ordered slice and true if graph is a valid DAG.
// Returns nil and false if the graph is undirected or contains cycles.
func (sorter *KahnTopologicalSort[V]) Sort(graph *Graph[V]) ([]V, bool) {
	if graph == nil || !graph.IsDirected() {
		return nil, false
	}

	allVertices := graph.Vertices()
	totalVertices := len(allVertices)
	if totalVertices == 0 {
		return []V{}, true
	}

	inDegreeMap := make(map[V]int, totalVertices)
	for _, vertex := range allVertices {
		inDegreeMap[vertex] = 0
	}
	for _, vertex := range allVertices {
		for _, neighborVertex := range graph.Neighbors(vertex) {
			inDegreeMap[neighborVertex]++
		}
	}

	zeroInDegreeQueue := make([]V, 0)
	for _, vertex := range allVertices {
		if inDegreeMap[vertex] == 0 {
			zeroInDegreeQueue = append(zeroInDegreeQueue, vertex)
		}
	}

	topologicalOrder := make([]V, 0, totalVertices)

	for len(zeroInDegreeQueue) > 0 {
		currentVertex := zeroInDegreeQueue[0]
		zeroInDegreeQueue = zeroInDegreeQueue[1:]
		topologicalOrder = append(topologicalOrder, currentVertex)

		for _, neighborVertex := range graph.Neighbors(currentVertex) {
			inDegreeMap[neighborVertex]--
			if inDegreeMap[neighborVertex] == 0 {
				zeroInDegreeQueue = append(zeroInDegreeQueue, neighborVertex)
			}
		}
	}

	if len(topologicalOrder) != totalVertices {
		// Graph contains at least one directed cycle
		return nil, false
	}

	return topologicalOrder, true
}
