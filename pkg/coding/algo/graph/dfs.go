package graph

// DepthFirstSearch 實作深度優先走訪演算法（Depth-First Search, DFS）。
//
// 演算法核心概念（High-Level Explanation）：
//  1. 深入探訪與回溯（Deep Dive & Backtracking）：沿著圖的分支優先向深處遞迴探訪，
//     直到無法深入後回溯至上一層繼續探索其餘相鄰分支。
//  2. 環路偵測（Cycle Detection）：藉由維護遞迴呼叫堆疊標記（onStackMap），若發現鄰居頂點已存在於當前活躍呼叫堆疊上，
//     即代表圖中存在環路（有向環或無向非反向邊環）。
//  3. 完成順序（Finish Order）：在遞迴返回時將頂點依序推入 finishOrder，其逆序即可作為 DAG 的拓撲排序。
//
// 時間複雜度：O(V + E)；空間複雜度為遞迴呼叫堆疊 O(V)。
type DepthFirstSearch[V comparable] struct {
	graph *Graph[V]
}

// NewDFS constructs a DepthFirstSearch runner for the specified graph.
func NewDFS[V comparable](graph *Graph[V]) *DepthFirstSearch[V] {
	return &DepthFirstSearch[V]{
		graph: graph,
	}
}

// Execute performs depth-first traversal starting from startVertex.
func (runner *DepthFirstSearch[V]) Execute(startVertex V) *DFSResult[V] {
	result := &DFSResult[V]{
		startVertex:    startVertex,
		visitedOrder:   make([]V, 0),
		visitedSet:     make(map[V]bool),
		predecessorMap: make(map[V]V),
		finishOrder:    make([]V, 0),
		hasCycle:       false,
		isDirected:     runner.graph != nil && runner.graph.IsDirected(),
	}

	if runner.graph == nil || !runner.graph.HasVertex(startVertex) {
		return result
	}

	onStackMap := make(map[V]bool)
	runner.traverseRecursive(startVertex, startVertex, false, onStackMap, result)

	return result
}

// ExecuteAll performs depth-first traversal over all vertices in the graph,
// covering all disconnected components. Useful for cycle detection and topological sorting.
func (runner *DepthFirstSearch[V]) ExecuteAll() *DFSResult[V] {
	result := &DFSResult[V]{
		visitedOrder:   make([]V, 0),
		visitedSet:     make(map[V]bool),
		predecessorMap: make(map[V]V),
		finishOrder:    make([]V, 0),
		hasCycle:       false,
		isDirected:     runner.graph != nil && runner.graph.IsDirected(),
	}

	if runner.graph == nil || runner.graph.VertexCount() == 0 {
		return result
	}

	onStackMap := make(map[V]bool)
	for _, vertex := range runner.graph.Vertices() {
		if !result.visitedSet[vertex] {
			runner.traverseRecursive(vertex, vertex, false, onStackMap, result)
		}
	}

	return result
}

func (runner *DepthFirstSearch[V]) traverseRecursive(
	currentVertex V,
	parentVertex V,
	hasParent bool,
	onStackMap map[V]bool,
	result *DFSResult[V],
) {
	result.visitedSet[currentVertex] = true
	onStackMap[currentVertex] = true
	result.visitedOrder = append(result.visitedOrder, currentVertex)

	for _, neighborVertex := range runner.graph.Neighbors(currentVertex) {
		if runner.graph.IsDirected() {
			if onStackMap[neighborVertex] {
				result.hasCycle = true
			}
		} else {
			if result.visitedSet[neighborVertex] && hasParent && neighborVertex != parentVertex {
				result.hasCycle = true
			}
		}

		if !result.visitedSet[neighborVertex] {
			result.predecessorMap[neighborVertex] = currentVertex
			runner.traverseRecursive(neighborVertex, currentVertex, true, onStackMap, result)
		}
	}

	onStackMap[currentVertex] = false
	result.finishOrder = append(result.finishOrder, currentVertex)
}
