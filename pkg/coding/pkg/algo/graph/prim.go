package graph

import (
	ds "coding/pkg/data_structure/heap"
)

// Prim 實作普林最小生成樹演算法（Prim's Algorithm）。
//
// 演算法核心概念（High-Level Explanation）：
//  1. 頂點割邊擴張（Cut Property & Greedy Vertex Growth）：從任意起點（或未造訪頂點）出發，將其標記為已造訪，
//     並將其所有連外邊推入最小優先佇列（Min-Heap Priority Queue）。
//  2. 挑選最輕外向邊：每次自優先佇列中彈出權重最小的邊。若其目標頂點尚未造訪，則將該邊納入生成樹，
//     並將新頂點的所有未造訪鄰邊推入佇列。
//  3. 森林覆蓋：若圖中存在多個連通分量，外層迴圈遍歷所有未造訪節點重新發起生長，自動產出最小生成森林（MSF）。
//
// 時間複雜度：O(E log V)；空間複雜度 O(V + E)。
type Prim[V comparable, W NumericWeight] struct {
	graph *WeightedGraph[V, W]
}

// NewPrim creates a new Prim runner for the specified weighted graph.
func NewPrim[V comparable, W NumericWeight](graph *WeightedGraph[V, W]) *Prim[V, W] {
	return &Prim[V, W]{
		graph: graph,
	}
}

// Execute computes the Minimum Spanning Tree (or Forest if disconnected) using Prim's algorithm.
// If the graph is directed or nil, it returns an empty result with IsSpanningTree=false.
func (runner *Prim[V, W]) Execute() *MSTResult[V, W] {
	if runner.graph == nil || runner.graph.IsDirected() {
		return &MSTResult[V, W]{
			edges:       make([]WeightedEdge[V, W], 0),
			totalWeight: 0,
			isSpanning:  false,
		}
	}

	totalVertices := runner.graph.VertexCount()
	if totalVertices == 0 {
		return &MSTResult[V, W]{
			edges:       make([]WeightedEdge[V, W], 0),
			totalWeight: 0,
			isSpanning:  true,
		}
	}
	if totalVertices == 1 {
		return &MSTResult[V, W]{
			edges:       make([]WeightedEdge[V, W], 0),
			totalWeight: 0,
			isSpanning:  true,
		}
	}

	visited := make(map[V]bool, totalVertices)
	mstEdges := make([]WeightedEdge[V, W], 0, totalVertices-1)
	var totalWeight W

	priorityQueue := ds.NewPriorityQueue(func(edgeA, edgeB WeightedEdge[V, W]) bool {
		return edgeA.Weight < edgeB.Weight
	})

	for _, startVertex := range runner.graph.Vertices() {
		if visited[startVertex] {
			continue
		}

		visited[startVertex] = true
		for _, neighbor := range runner.graph.Neighbors(startVertex) {
			if !visited[neighbor.Vertex] {
				priorityQueue.Push(WeightedEdge[V, W]{
					Source:      startVertex,
					Destination: neighbor.Vertex,
					Weight:      neighbor.Weight,
				})
			}
		}

		for priorityQueue.Len() > 0 {
			minEdge := priorityQueue.Pop()
			if visited[minEdge.Destination] {
				continue
			}

			visited[minEdge.Destination] = true
			mstEdges = append(mstEdges, minEdge)
			totalWeight += minEdge.Weight

			for _, neighbor := range runner.graph.Neighbors(minEdge.Destination) {
				if !visited[neighbor.Vertex] {
					priorityQueue.Push(WeightedEdge[V, W]{
						Source:      minEdge.Destination,
						Destination: neighbor.Vertex,
						Weight:      neighbor.Weight,
					})
				}
			}
		}
	}

	isSpanning := len(mstEdges) == totalVertices-1
	return &MSTResult[V, W]{
		edges:       mstEdges,
		totalWeight: totalWeight,
		isSpanning:  isSpanning,
	}
}

// ExecuteFrom computes the Minimum Spanning Tree starting specifically from startVertex.
// It will only span the connected component containing startVertex.
func (runner *Prim[V, W]) ExecuteFrom(startVertex V) *MSTResult[V, W] {
	if runner.graph == nil || runner.graph.IsDirected() || !runner.graph.HasVertex(startVertex) {
		return &MSTResult[V, W]{
			edges:       make([]WeightedEdge[V, W], 0),
			totalWeight: 0,
			isSpanning:  false,
		}
	}

	totalVertices := runner.graph.VertexCount()
	if totalVertices <= 1 {
		return &MSTResult[V, W]{
			edges:       make([]WeightedEdge[V, W], 0),
			totalWeight: 0,
			isSpanning:  true,
		}
	}

	visited := make(map[V]bool, totalVertices)
	mstEdges := make([]WeightedEdge[V, W], 0, totalVertices-1)
	var totalWeight W

	priorityQueue := ds.NewPriorityQueue(func(edgeA, edgeB WeightedEdge[V, W]) bool {
		return edgeA.Weight < edgeB.Weight
	})

	visited[startVertex] = true
	for _, neighbor := range runner.graph.Neighbors(startVertex) {
		priorityQueue.Push(WeightedEdge[V, W]{
			Source:      startVertex,
			Destination: neighbor.Vertex,
			Weight:      neighbor.Weight,
		})
	}

	for priorityQueue.Len() > 0 {
		minEdge := priorityQueue.Pop()
		if visited[minEdge.Destination] {
			continue
		}

		visited[minEdge.Destination] = true
		mstEdges = append(mstEdges, minEdge)
		totalWeight += minEdge.Weight

		if len(mstEdges) == totalVertices-1 {
			break
		}

		for _, neighbor := range runner.graph.Neighbors(minEdge.Destination) {
			if !visited[neighbor.Vertex] {
				priorityQueue.Push(WeightedEdge[V, W]{
					Source:      minEdge.Destination,
					Destination: neighbor.Vertex,
					Weight:      neighbor.Weight,
				})
			}
		}
	}

	isSpanning := len(mstEdges) == totalVertices-1
	return &MSTResult[V, W]{
		edges:       mstEdges,
		totalWeight: totalWeight,
		isSpanning:  isSpanning,
	}
}
