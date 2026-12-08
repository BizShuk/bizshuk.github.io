package graph

import (
	"container/heap"
)

// Dijkstra 實作戴克斯特拉單源最短路徑演算法（Dijkstra's Algorithm）。
//
// 演算法核心概念（High-Level Explanation）：
//  1. 貪婪鬆弛策略（Greedy Edge Relaxation）：維護從起點出發至各節點的當前最短距離估計值 distanceMap。
//  2. 最小優先佇列（Min-Heap Priority Queue）：每次自佇列中彈出當前距離最小之未確定節點 u，
//     標記為已確認（Visited），並遍歷其相鄰邊 (u, v, weight)。
//  3. 三角不等式鬆弛：若經由 u 到達 v 之總距離小於 v 既有記錄，則更新 distanceMap[v] 與 predecessorMap[v]，
//     並將新距離推入優先佇列。
//
// 時間複雜度：O((V + E) log V)；空間複雜度 O(V)。要求邊權重不得為負值。
type Dijkstra[V comparable, W NumericWeight] struct {
	graph *WeightedGraph[V, W]
}

// NewDijkstra creates a new Dijkstra runner for the specified weighted graph.
func NewDijkstra[V comparable, W NumericWeight](graph *WeightedGraph[V, W]) *Dijkstra[V, W] {
	return &Dijkstra[V, W]{
		graph: graph,
	}
}

// Execute computes shortest paths from startVertex to all reachable vertices.
func (runner *Dijkstra[V, W]) Execute(startVertex V) *DijkstraResult[V, W] {
	result := &DijkstraResult[V, W]{
		startVertex:    startVertex,
		distanceMap:    make(map[V]W),
		predecessorMap: make(map[V]V),
		visitedSet:     make(map[V]bool),
	}

	if runner.graph == nil || !runner.graph.HasVertex(startVertex) {
		return result
	}

	var zeroWeight W
	result.distanceMap[startVertex] = zeroWeight

	minQueue := &dijkstraPriorityQueue[V, W]{}
	heap.Init(minQueue)
	heap.Push(minQueue, priorityQueueItem[V, W]{
		vertex:   startVertex,
		distance: zeroWeight,
	})

	for minQueue.Len() > 0 {
		poppedItem := heap.Pop(minQueue).(priorityQueueItem[V, W])
		currentVertex := poppedItem.vertex
		currentDistance := poppedItem.distance

		if result.visitedSet[currentVertex] {
			continue
		}
		result.visitedSet[currentVertex] = true

		for _, adjacentNeighbor := range runner.graph.Neighbors(currentVertex) {
			neighborVertex := adjacentNeighbor.Vertex
			edgeWeight := adjacentNeighbor.Weight

			if result.visitedSet[neighborVertex] {
				continue
			}

			newDistance := currentDistance + edgeWeight
			existingDistance, exists := result.distanceMap[neighborVertex]

			if !exists || newDistance < existingDistance {
				result.distanceMap[neighborVertex] = newDistance
				result.predecessorMap[neighborVertex] = currentVertex
				heap.Push(minQueue, priorityQueueItem[V, W]{
					vertex:   neighborVertex,
					distance: newDistance,
				})
			}
		}
	}

	return result
}
