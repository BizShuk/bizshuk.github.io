package graph

import (
	"sort"
)

// KruskalMST [MST] 依據當前圖執行 Kruskal 演算法建構最小生成樹（或最小生成森林）。
// 回傳所產生的生成圖，以及布林值指出該圖是否構成涵蓋全頂點的單一完整生成樹。
func (g *Graph) KruskalMST() (*Graph, bool) {
	if g == nil || len(g.nodes) == 0 {
		return NewGraph(0, nil), false
	}

	mstGraph := NewGraph(0, nil)

	nodeMapByOriginal := make(map[*Node]*Node, len(g.nodes))
	for _, orig := range g.nodes {
		mstNode := orig.Clone()
		mstGraph.nodes = append(mstGraph.nodes, mstNode)
		mstGraph.nodeMap[mstNode] = true
		nodeMapByOriginal[orig] = mstNode
		mstGraph.numSet++
	}

	// 複製並依邊權重遞增排序（Greedy Edge Sorting）
	sortedEdges := make([]*Edge, len(g.edges))
	copy(sortedEdges, g.edges)
	sort.Slice(sortedEdges, func(i, j int) bool {
		return sortedEdges[i].weight < sortedEdges[j].weight
	})

	for _, edge := range sortedEdges {
		if edge == nil || edge.from == nil || edge.to == nil {
			continue
		}
		u := nodeMapByOriginal[edge.from]
		v := nodeMapByOriginal[edge.to]
		if u == nil || v == nil {
			continue
		}

		if mstGraph.Union(u, v) {
			mstEdge := NewEdge(u, v, edge.weight)
			u.edges = append(u.edges, mstEdge)
			v.edges = append(v.edges, NewEdge(v, u, edge.weight))
			mstGraph.edges = append(mstGraph.edges, mstEdge)

			if len(mstGraph.edges) == len(mstGraph.nodes)-1 {
				break
			}
		}
	}

	return mstGraph, mstGraph.IsSpanningTree()
}
