package graph

import (
	ds "coding/pkg/data_structure/union_find"
)

// MinimumSpanningForest 實作最小生成森林分析與圖分割演算法（MSF & Graph Partitioning）。
//
// 演算法核心概念（High-Level Explanation）：
//  1. 森林拓撲結構化：針對任意連通或非連通圖計算最小生成邊集合，並利用並查集（Union-Find）將全圖劃分為
//     個別獨立的連通樹組件（SpanningTree），明確標識每個樹的根節點、頂點群、樹邊與分量總權重。
//  2. 割邊聚類分割（Single-Linkage Clustering）：欲將圖劃分為 K 個連通群集時，藉由自生成森林中割除
//     (K - 初始分量數) 條權重最大的邊，實現組件間距最大化（Maximum Spacing）。
//  3. 極小化極大邊權重（Minimax Edge Weight）：割邊後剩餘邊集之最大權重即為群集內部瓶頸成本之理論下界。
//
// 時間複雜度：O(E log E)；空間複雜度 O(V + E)。
type MinimumSpanningForest[V comparable, W NumericWeight] struct {
	graph *WeightedGraph[V, W]
}

// NewMinimumSpanningForest 建立指定加權圖的最小生成森林分析器。
func NewMinimumSpanningForest[V comparable, W NumericWeight](graph *WeightedGraph[V, W]) *MinimumSpanningForest[V, W] {
	return &MinimumSpanningForest[V, W]{
		graph: graph,
	}
}

// Execute 計算最小生成森林並將其拆解組織為個別連通樹組件。
// 若圖為有向圖或為 nil，回傳 IsSpanningTree=false 之空結果。
func (runner *MinimumSpanningForest[V, W]) Execute() *MSFResult[V, W] {
	if runner.graph == nil || runner.graph.IsDirected() {
		return &MSFResult[V, W]{
			trees:       make([]SpanningTree[V, W], 0),
			allEdges:    make([]WeightedEdge[V, W], 0),
			totalWeight: 0,
			isSpanning:  false,
		}
	}

	vertices := runner.graph.Vertices()
	vertexCount := len(vertices)
	if vertexCount == 0 {
		return &MSFResult[V, W]{
			trees:       make([]SpanningTree[V, W], 0),
			allEdges:    make([]WeightedEdge[V, W], 0),
			totalWeight: 0,
			isSpanning:  true,
		}
	}

	mstResult := FindMSTKruskal(vertices, runner.graph.Edges())
	mstEdges := mstResult.Edges()

	vertexIndexMap := make(map[V]int, vertexCount)
	for index, vertex := range vertices {
		vertexIndexMap[vertex] = index
	}

	disjointSet := ds.NewUnionFind(vertexCount)
	disjointSet.InitAll()
	for _, edge := range mstEdges {
		disjointSet.Union(vertexIndexMap[edge.Source], vertexIndexMap[edge.Destination])
	}

	componentRoots := make([]int, 0)
	rootSeen := make(map[int]bool)
	for index := range vertices {
		root := disjointSet.Find(index)
		if !rootSeen[root] {
			rootSeen[root] = true
			componentRoots = append(componentRoots, root)
		}
	}

	treeMap := make(map[int]*SpanningTree[V, W], len(componentRoots))
	for _, root := range componentRoots {
		treeMap[root] = &SpanningTree[V, W]{
			Root:     vertices[root],
			Vertices: make([]V, 0),
			Edges:    make([]WeightedEdge[V, W], 0),
		}
	}

	for index, vertex := range vertices {
		root := disjointSet.Find(index)
		treeMap[root].Vertices = append(treeMap[root].Vertices, vertex)
	}

	for _, edge := range mstEdges {
		root := disjointSet.Find(vertexIndexMap[edge.Source])
		treeMap[root].Edges = append(treeMap[root].Edges, edge)
		treeMap[root].TotalWeight += edge.Weight
	}

	trees := make([]SpanningTree[V, W], 0, len(componentRoots))
	for _, root := range componentRoots {
		trees = append(trees, *treeMap[root])
	}

	isSpanning := len(trees) == 1 && vertexCount > 0
	return &MSFResult[V, W]{
		trees:       trees,
		allEdges:    mstEdges,
		totalWeight: mstResult.TotalWeight(),
		isSpanning:  isSpanning,
	}
}
