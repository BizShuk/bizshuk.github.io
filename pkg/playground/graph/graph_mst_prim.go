package graph

import (
	"container/heap"
)

// PrimMST [MST] 依據當前圖執行 Prim 演算法建構最小生成樹（或最小生成森林）。
// MST 定義於無向圖：與 Kruskal 一致，每條邊不論儲存方向皆可雙向延伸。
// 回傳所產生的生成圖，以及布林值指出該圖是否構成涵蓋全頂點的單一完整生成樹。
func (g *Graph) PrimMST() (*Graph, bool) {
	if g == nil || len(g.nodes) == 0 {
		return NewGraph(0, nil), false
	}

	g.ResetVisited()
	defer g.ResetVisited()

	adj := g.undirectedAdjacency()
	mst := NewGraph(0, nil)
	nodeMapByOriginal := make(map[*Node]*Node, len(g.nodes))

	for _, gn := range g.nodes {
		if gn.visited {
			continue
		}
		gn.visited = true
		startClone := gn.Clone()
		mst.AddNode(startClone)
		nodeMapByOriginal[gn] = startClone

		minH := &MinHeap{}
		pushFrontier := func(from *Node) {
			for _, edge := range adj[from] {
				if !edge.to.visited {
					heap.Push(minH, edge)
				}
			}
		}
		pushFrontier(gn)

		for minH.Len() > 0 {
			edge := heap.Pop(minH).(*Edge)
			if edge.to.visited {
				continue
			}

			edge.to.visited = true
			toClone := edge.to.Clone()
			mst.AddNode(toClone)
			nodeMapByOriginal[edge.to] = toClone

			mst.AddEdge(NewEdge(nodeMapByOriginal[edge.from], toClone, edge.weight))

			pushFrontier(edge.to)
		}
	}

	mst.ResetVisited()
	return mst, mst.IsSpanningTree()
}

// undirectedAdjacency 由 g.edges 建立無向鄰接表：每條邊同時登記正向與反向，方向統一為「自鍵節點出發」。
func (g *Graph) undirectedAdjacency() map[*Node][]*Edge {
	adj := make(map[*Node][]*Edge, len(g.nodes))
	for _, edge := range g.edges {
		if edge == nil || edge.from == nil || edge.to == nil {
			continue
		}
		adj[edge.from] = append(adj[edge.from], NewEdge(edge.from, edge.to, edge.weight))
		adj[edge.to] = append(adj[edge.to], NewEdge(edge.to, edge.from, edge.weight))
	}
	return adj
}
