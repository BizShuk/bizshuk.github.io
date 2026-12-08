package graph

// BreadthFirstSearch 實作廣度優先走訪演算法（Breadth-First Search, BFS）。
//
// 演算法核心概念（High-Level Explanation）：
//  1. 佇列階層擴散（Queue-based Level-order Traversal）：以先進先出（FIFO）佇列維護待造訪節點，
//     由起點出發逐層向外探索鄰接節點。
//  2. 最短路徑步數（Unweighted Shortest Path）：對於無權重圖，節點首度被移入佇列時所累計的步數即為單源最短步數距離。
//  3. 前驅樹回溯：透過 predecessorMap 記錄各頂點的父節點，可於 O(步數) 時間內反向重構完整最短路徑。
//
// 時間複雜度：O(V + E)；空間複雜度 O(V)。
type BreadthFirstSearch[V comparable] struct {
	graph *Graph[V]
}

// NewBFS constructs a BreadthFirstSearch runner for the specified graph.
func NewBFS[V comparable](graph *Graph[V]) *BreadthFirstSearch[V] {
	return &BreadthFirstSearch[V]{
		graph: graph,
	}
}

// Execute performs breadth-first traversal starting from startVertex.
func (runner *BreadthFirstSearch[V]) Execute(startVertex V) *BFSResult[V] {
	result := &BFSResult[V]{
		startVertex:    startVertex,
		visitedOrder:   make([]V, 0),
		distanceMap:    make(map[V]int),
		predecessorMap: make(map[V]V),
		visitedSet:     make(map[V]bool),
	}

	if runner.graph == nil || !runner.graph.HasVertex(startVertex) {
		return result
	}

	queue := []V{startVertex}
	result.visitedSet[startVertex] = true
	result.distanceMap[startVertex] = 0

	for len(queue) > 0 {
		currentVertex := queue[0]
		queue = queue[1:]
		result.visitedOrder = append(result.visitedOrder, currentVertex)

		for _, neighborVertex := range runner.graph.Neighbors(currentVertex) {
			if !result.visitedSet[neighborVertex] {
				result.visitedSet[neighborVertex] = true
				result.distanceMap[neighborVertex] = result.distanceMap[currentVertex] + 1
				result.predecessorMap[neighborVertex] = currentVertex
				queue = append(queue, neighborVertex)
			}
		}
	}

	return result
}
