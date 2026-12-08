package graph

// SecondMST 實作次小生成樹演算法（Second Minimum Spanning Tree）。
//
// 演算法核心概念（High-Level Explanation）：
//  1. 基底最優 MST 求解：先以 Kruskal/Prim 求得全圖最佳最小生成樹 T。若圖非連通則無生成樹存在。
//  2. 邊替換環路檢查（Edge Replacement & Cycle Elimination）：
//     遍歷所有不在 T 中的非樹邊 e = (u, v, weight)。若將 e 加入 T，會在樹上形成唯一簡單環。
//  3. 最大瓶頸邊替換：在 T 上尋找 u 到 v 路徑上權重最大的邊 maxEdge，以 e 取代 maxEdge 可形成新的合法生成樹，
//     權重增量為 diff = e.Weight - maxEdge.Weight。
//  4. 模式選擇：
//     - 嚴格次小（Strictly Greater）：要求 diff > 0。
//     - 非嚴格次小（Alternative Tree）：允許 diff >= 0，即尋找與最優 MST 邊集相異的次優解。
//
// 時間複雜度：O(E * V)；空間複雜度 O(V + E)。
type SecondMST[V comparable, W NumericWeight] struct {
	graph *WeightedGraph[V, W]
}

// NewSecondMST creates a new SecondMST runner for the specified weighted graph.
func NewSecondMST[V comparable, W NumericWeight](graph *WeightedGraph[V, W]) *SecondMST[V, W] {
	return &SecondMST[V, W]{
		graph: graph,
	}
}

// Execute computes the second minimum spanning tree.
// If strict is true, it finds a spanning tree whose total weight is strictly greater than the optimal MST.
// If strict is false, it finds the next best spanning tree whose edge set differs from the MST (weight >= optimal).
func (runner *SecondMST[V, W]) Execute(strict bool) *SecondMSTResult[V, W] {
	if runner.graph == nil || runner.graph.IsDirected() || runner.graph.VertexCount() <= 1 {
		return &SecondMSTResult[V, W]{
			edges: make([]WeightedEdge[V, W], 0),
			found: false,
		}
	}

	mstResult := NewKruskal(runner.graph).Execute()
	if !mstResult.IsSpanningTree() {
		return &SecondMSTResult[V, W]{
			edges: make([]WeightedEdge[V, W], 0),
			found: false,
		}
	}

	mstEdges := mstResult.Edges()
	type treeNeighbor struct {
		destination  V
		weight       W
		originalEdge WeightedEdge[V, W]
	}

	treeAdjacency := make(map[V][]treeNeighbor)
	isMstEdge := make(map[WeightedEdge[V, W]]bool)
	for _, edge := range mstEdges {
		isMstEdge[edge] = true
		isMstEdge[WeightedEdge[V, W]{Source: edge.Destination, Destination: edge.Source, Weight: edge.Weight}] = true

		treeAdjacency[edge.Source] = append(treeAdjacency[edge.Source], treeNeighbor{
			destination:  edge.Destination,
			weight:       edge.Weight,
			originalEdge: edge,
		})
		treeAdjacency[edge.Destination] = append(treeAdjacency[edge.Destination], treeNeighbor{
			destination:  edge.Source,
			weight:       edge.Weight,
			originalEdge: edge,
		})
	}

	findMaxEdgeOnTreePath := func(startVertex, targetVertex V, weightThreshold W, requireStrictlyLess bool) (WeightedEdge[V, W], bool) {
		visited := make(map[V]bool)
		queue := []V{startVertex}
		visited[startVertex] = true

		type parentInfo struct {
			prevVertex V
			edgeTaken  WeightedEdge[V, W]
		}
		parents := make(map[V]parentInfo)

		found := false
		for len(queue) > 0 {
			current := queue[0]
			queue = queue[1:]

			if current == targetVertex {
				found = true
				break
			}

			for _, neighbor := range treeAdjacency[current] {
				if !visited[neighbor.destination] {
					visited[neighbor.destination] = true
					parents[neighbor.destination] = parentInfo{
						prevVertex: current,
						edgeTaken:  neighbor.originalEdge,
					}
					queue = append(queue, neighbor.destination)
				}
			}
		}

		if !found {
			var emptyEdge WeightedEdge[V, W]
			return emptyEdge, false
		}

		var bestEdge WeightedEdge[V, W]
		bestEdgeFound := false

		curr := targetVertex
		for curr != startVertex {
			info := parents[curr]
			edge := info.edgeTaken

			eligible := true
			if requireStrictlyLess && edge.Weight >= weightThreshold {
				eligible = false
			}

			if eligible {
				if !bestEdgeFound || edge.Weight > bestEdge.Weight {
					bestEdge = edge
					bestEdgeFound = true
				}
			}

			curr = info.prevVertex
		}

		return bestEdge, bestEdgeFound
	}

	var bestDiff W
	var bestAdded WeightedEdge[V, W]
	var bestRemoved WeightedEdge[V, W]
	replacementFound := false

	allEdges := runner.graph.Edges()
	for _, edge := range allEdges {
		if isMstEdge[edge] {
			continue
		}

		maxTreeEdge, hasCandidate := findMaxEdgeOnTreePath(edge.Source, edge.Destination, edge.Weight, strict)
		if !hasCandidate {
			continue
		}

		diff := edge.Weight - maxTreeEdge.Weight
		if strict && diff <= 0 {
			continue
		}
		if !strict && diff < 0 {
			continue
		}

		if !replacementFound || diff < bestDiff {
			bestDiff = diff
			bestAdded = edge
			bestRemoved = maxTreeEdge
			replacementFound = true
		}
	}

	if !replacementFound {
		return &SecondMSTResult[V, W]{
			edges: make([]WeightedEdge[V, W], 0),
			found: false,
		}
	}

	secondEdges := make([]WeightedEdge[V, W], 0, len(mstEdges))
	removedReversed := WeightedEdge[V, W]{Source: bestRemoved.Destination, Destination: bestRemoved.Source, Weight: bestRemoved.Weight}
	for _, edge := range mstEdges {
		if edge == bestRemoved || edge == removedReversed {
			continue
		}
		secondEdges = append(secondEdges, edge)
	}
	secondEdges = append(secondEdges, bestAdded)

	return &SecondMSTResult[V, W]{
		edges:            secondEdges,
		totalWeight:      mstResult.TotalWeight() + bestDiff,
		addedEdge:        bestAdded,
		removedEdge:      bestRemoved,
		weightDifference: bestDiff,
		found:            true,
	}
}
