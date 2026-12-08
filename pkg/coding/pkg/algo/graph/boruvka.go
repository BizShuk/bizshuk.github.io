package graph

import (
	ds "coding/pkg/data_structure/union_find"
)

// Boruvka 實作博魯夫卡（索林）最小生成樹演算法（Borůvka's / Sollin's Algorithm）。
//
// 演算法核心概念（High-Level Explanation）：
//  1. 連通分量平行尋優（Parallel Component Contraction）：初始時每個節點各自為一獨立連通分量。
//  2. 每輪搜尋最輕出邊：在每一輪中，遍歷全圖所有邊，為每個連通分量找出連接至外部其他分量的最低權重邊。
//  3. 同步合併與分量減半：將本輪各分量所挑選之最輕邊利用 Union-Find 執行合併；每輪使圖中連通分量數量至少減半，
//     在至多 O(log V) 輪次內即可完成全圖最小生成樹或森林的構建。
//
// 時間複雜度：O(E log V)；空間複雜度 O(V + E)。
type Boruvka[V comparable, W NumericWeight] struct {
	graph *WeightedGraph[V, W]
}

// NewBoruvka creates a new Boruvka runner for the specified weighted graph.
func NewBoruvka[V comparable, W NumericWeight](graph *WeightedGraph[V, W]) *Boruvka[V, W] {
	return &Boruvka[V, W]{
		graph: graph,
	}
}

// Execute computes the Minimum Spanning Tree or Forest using Boruvka's component contraction algorithm.
// If the graph is directed or nil, it returns an empty result with IsSpanningTree=false.
func (runner *Boruvka[V, W]) Execute() *MSTResult[V, W] {
	if runner.graph == nil || runner.graph.IsDirected() {
		return &MSTResult[V, W]{
			edges:       make([]WeightedEdge[V, W], 0),
			totalWeight: 0,
			isSpanning:  false,
		}
	}

	return FindMSTBoruvka(runner.graph.Vertices(), runner.graph.Edges())
}

// FindMSTBoruvka computes the Minimum Spanning Tree or Forest directly using Boruvka's algorithm on raw vertices and edges.
func FindMSTBoruvka[V comparable, W NumericWeight](vertices []V, edges []WeightedEdge[V, W]) *MSTResult[V, W] {
	vertexCount := len(vertices)
	if vertexCount <= 1 {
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

	type indexedEdge struct {
		sourceIndex      int
		destinationIndex int
		edge             WeightedEdge[V, W]
	}

	validEdges := make([]indexedEdge, 0, len(edges))
	for _, edge := range edges {
		sourceIndex, hasSource := vertexIndexMap[edge.Source]
		destinationIndex, hasDestination := vertexIndexMap[edge.Destination]
		if hasSource && hasDestination && sourceIndex != destinationIndex {
			validEdges = append(validEdges, indexedEdge{
				sourceIndex:      sourceIndex,
				destinationIndex: destinationIndex,
				edge:             edge,
			})
		}
	}

	disjointSet := ds.NewUnionFind(vertexCount)
	disjointSet.InitAll()

	mstEdges := make([]WeightedEdge[V, W], 0, vertexCount-1)
	var totalWeight W

	for disjointSet.Sets() > 1 {
		cheapestEdgeIndex := make([]int, vertexCount)
		for index := range cheapestEdgeIndex {
			cheapestEdgeIndex[index] = -1
		}

		for edgeIndex, edgeData := range validEdges {
			rootSource := disjointSet.Find(edgeData.sourceIndex)
			rootDestination := disjointSet.Find(edgeData.destinationIndex)
			if rootSource == rootDestination {
				continue
			}

			if cheapestEdgeIndex[rootSource] == -1 || edgeData.edge.Weight < validEdges[cheapestEdgeIndex[rootSource]].edge.Weight {
				cheapestEdgeIndex[rootSource] = edgeIndex
			}
			if cheapestEdgeIndex[rootDestination] == -1 || edgeData.edge.Weight < validEdges[cheapestEdgeIndex[rootDestination]].edge.Weight {
				cheapestEdgeIndex[rootDestination] = edgeIndex
			}
		}

		edgesAddedInRound := 0
		for componentIndex := 0; componentIndex < vertexCount; componentIndex++ {
			bestEdgeIndex := cheapestEdgeIndex[componentIndex]
			if bestEdgeIndex == -1 {
				continue
			}

			edgeData := validEdges[bestEdgeIndex]
			if disjointSet.Union(edgeData.sourceIndex, edgeData.destinationIndex) {
				mstEdges = append(mstEdges, edgeData.edge)
				totalWeight += edgeData.edge.Weight
				edgesAddedInRound++
				if len(mstEdges) == vertexCount-1 {
					break
				}
			}
		}

		if edgesAddedInRound == 0 {
			break
		}
	}

	isSpanning := len(mstEdges) == vertexCount-1
	return &MSTResult[V, W]{
		edges:       mstEdges,
		totalWeight: totalWeight,
		isSpanning:  isSpanning,
	}
}
