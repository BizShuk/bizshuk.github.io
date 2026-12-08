package graph

import (
	"sort"
)

// MSFResult 封裝完整最小生成森林分析結果，組織為獨立的樹組件與邊集合。
type MSFResult[V comparable, W NumericWeight] struct {
	trees       []SpanningTree[V, W]
	allEdges    []WeightedEdge[V, W]
	totalWeight W
	isSpanning  bool
}

// Trees 回傳森林中所有生成樹組件的複本。
func (result *MSFResult[V, W]) Trees() []SpanningTree[V, W] {
	copiedTrees := make([]SpanningTree[V, W], len(result.trees))
	copy(copiedTrees, result.trees)
	return copiedTrees
}

// ComponentCount 回傳森林中連通樹組件的總數量。
func (result *MSFResult[V, W]) ComponentCount() int {
	return len(result.trees)
}

// Edges 回傳最小生成森林中所有邊的複本。
func (result *MSFResult[V, W]) Edges() []WeightedEdge[V, W] {
	copiedEdges := make([]WeightedEdge[V, W], len(result.allEdges))
	copy(copiedEdges, result.allEdges)
	return copiedEdges
}

// TotalWeight 回傳最小生成森林所有邊權重的總和。
func (result *MSFResult[V, W]) TotalWeight() W {
	return result.totalWeight
}

// IsSpanningTree 回報森林是否構成單一連通生成樹（涵蓋全圖頂點）。
func (result *MSFResult[V, W]) IsSpanningTree() bool {
	return result.isSpanning
}

// EdgeCount 回傳森林中的總邊數。
func (result *MSFResult[V, W]) EdgeCount() int {
	return len(result.allEdges)
}

// SortedEdgeWeights 回傳森林中所有邊的權重（由小到大遞增排序）。
func (result *MSFResult[V, W]) SortedEdgeWeights() []W {
	weights := make([]W, len(result.allEdges))
	for index, edge := range result.allEdges {
		weights[index] = edge.Weight
	}
	sort.Slice(weights, func(indexA, indexB int) bool {
		return weights[indexA] < weights[indexB]
	})
	return weights
}

// Partition 藉由割除最重的邊，將森林分割為至多 maxComponents 個連通群集。
// 若初始分量數已超過 maxComponents 或 maxComponents < 1 則回傳 false。
func (result *MSFResult[V, W]) Partition(maxComponents int) (*MSFPartitionResult[V, W], bool) {
	initialComponents := len(result.trees)
	if maxComponents < 1 || initialComponents > maxComponents {
		return nil, false
	}

	totalVertices := 0
	for _, tree := range result.trees {
		totalVertices += len(tree.Vertices)
	}

	if totalVertices <= maxComponents || len(result.allEdges) == 0 {
		return &MSFPartitionResult[V, W]{
			ComponentCount:     totalVertices,
			CutEdges:           make([]WeightedEdge[V, W], 0),
			RemainingEdges:     make([]WeightedEdge[V, W], 0),
			MaxRemainingWeight: 0,
			MinCutWeight:       0,
		}, true
	}

	sortedEdges := make([]WeightedEdge[V, W], len(result.allEdges))
	copy(sortedEdges, result.allEdges)
	sort.Slice(sortedEdges, func(indexA, indexB int) bool {
		return sortedEdges[indexA].Weight < sortedEdges[indexB].Weight
	})

	edgesToCutCount := maxComponents - initialComponents
	if edgesToCutCount > len(sortedEdges) {
		edgesToCutCount = len(sortedEdges)
	}

	remainingCount := len(sortedEdges) - edgesToCutCount
	remainingEdges := sortedEdges[:remainingCount]
	cutEdges := sortedEdges[remainingCount:]

	var maxRemaining W
	if len(remainingEdges) > 0 {
		maxRemaining = remainingEdges[len(remainingEdges)-1].Weight
	}

	var minCut W
	if len(cutEdges) > 0 {
		minCut = cutEdges[0].Weight
	}

	return &MSFPartitionResult[V, W]{
		ComponentCount:     initialComponents + len(cutEdges),
		CutEdges:           cutEdges,
		RemainingEdges:     remainingEdges,
		MaxRemainingWeight: maxRemaining,
		MinCutWeight:       minCut,
	}, true
}

// MinimaxEdgeWeight 求解極小化極大分量權重問題（Minimax Component Weight）：
// 回傳在劃分為至多 maxComponents 個分量後，任意分量內部最大的邊權重。
func (result *MSFResult[V, W]) MinimaxEdgeWeight(maxComponents int) (W, bool) {
	partition, ok := result.Partition(maxComponents)
	if !ok {
		var zeroWeight W
		return zeroWeight, false
	}
	return partition.MaxRemainingWeight, true
}

// ToMSTResult 將森林結果轉換為標準 MSTResult 物件。
func (result *MSFResult[V, W]) ToMSTResult() *MSTResult[V, W] {
	return NewMSTResult(result.allEdges, result.totalWeight, result.isSpanning)
}
