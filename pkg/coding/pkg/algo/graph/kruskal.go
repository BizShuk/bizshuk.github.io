package graph

import (
	ds "coding/pkg/data_structure/union_find"
	"sort"
)

// Kruskal 實作克魯斯克爾最小生成樹演算法（Kruskal's Algorithm）。
//
// 演算法核心概念（High-Level Explanation）：
//  1. 邊權重貪婪排序（Greedy Edge Sorting）：將無向圖的所有邊依權重由小至大遞增排序。
//  2. 互斥集合防環（Cycle Detection via Union-Find）：依序檢查每條邊的兩端點；利用並查集（Disjoint-Set Union）
//     判定兩端是否已連通。若未連通則將其合併（Union）並納入 MST 邊集合；若已在同一集合則捨棄該邊以防止形成環路。
//  3. 提前終止：當已收集 V-1 條樹邊時即提前完成；若遍歷結束邊數不足 V-1，則代表原圖非連通，產出最小生成森林（MSF）。
//
// 時間複雜度：O(E log E)；空間複雜度 O(V + E)。
type Kruskal[V comparable, W NumericWeight] struct {
	graph *WeightedGraph[V, W]
}

// NewKruskal creates a new Kruskal runner for the specified weighted graph.
func NewKruskal[V comparable, W NumericWeight](graph *WeightedGraph[V, W]) *Kruskal[V, W] {
	return &Kruskal[V, W]{
		graph: graph,
	}
}

// Execute computes the Minimum Spanning Tree (or Forest) using Kruskal's greedy edge selection with Union-Find.
// If the graph is directed or nil, it returns an empty result with IsSpanningTree=false.
func (runner *Kruskal[V, W]) Execute() *MSTResult[V, W] {
	if runner.graph == nil || runner.graph.IsDirected() {
		return &MSTResult[V, W]{
			edges:       make([]WeightedEdge[V, W], 0),
			totalWeight: 0,
			isSpanning:  false,
		}
	}

	return FindMSTKruskal(runner.graph.Vertices(), runner.graph.Edges())
}

// FindMSTKruskal computes the Minimum Spanning Tree (or Forest) directly from vertex and edge collections.
func FindMSTKruskal[V comparable, W NumericWeight](vertices []V, edges []WeightedEdge[V, W]) *MSTResult[V, W] {
	vertexCount := len(vertices)
	if vertexCount == 0 {
		return &MSTResult[V, W]{
			edges:       make([]WeightedEdge[V, W], 0),
			totalWeight: 0,
			isSpanning:  true,
		}
	}
	if vertexCount == 1 {
		return &MSTResult[V, W]{
			edges:       make([]WeightedEdge[V, W], 0),
			totalWeight: 0,
			isSpanning:  true,
		}
	}

	vertexIndexMap := make(map[V]int, vertexCount)
	for index, vertex := range vertices {
		vertexIndexMap[vertex] = index
	}

	sortedEdges := make([]WeightedEdge[V, W], len(edges))
	copy(sortedEdges, edges)
	sort.Slice(sortedEdges, func(indexA, indexB int) bool {
		return sortedEdges[indexA].Weight < sortedEdges[indexB].Weight
	})

	disjointSet := ds.NewUnionFind(vertexCount)
	disjointSet.InitAll()

	mstEdges := make([]WeightedEdge[V, W], 0, vertexCount-1)
	var totalWeight W

	for _, edge := range sortedEdges {
		sourceIndex, hasSource := vertexIndexMap[edge.Source]
		destinationIndex, hasDestination := vertexIndexMap[edge.Destination]
		if !hasSource || !hasDestination {
			continue
		}

		if disjointSet.Union(sourceIndex, destinationIndex) {
			mstEdges = append(mstEdges, edge)
			totalWeight += edge.Weight
			if len(mstEdges) == vertexCount-1 {
				break
			}
		}
	}

	isSpanning := len(mstEdges) == vertexCount-1
	return &MSTResult[V, W]{
		edges:       mstEdges,
		totalWeight: totalWeight,
		isSpanning:  isSpanning,
	}
}
