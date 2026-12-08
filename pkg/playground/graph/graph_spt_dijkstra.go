package graph

import (
	"container/heap"
)

// DijkstraShortPath 依據當前無向圖與起點執行 Dijkstra 演算法建構最短路徑圖（Shortest-Path Tree / Graph）。
// 僅針對可達節點進行 Lazy Clone 並加入新圖，節點 weight 記錄從 start 到該頂點的最短累積距離，
// 邊保留原圖轉移權重。回傳所建立的生成圖以及布林值（指出是否成功涵蓋全圖頂點形成生成樹）。
// Dijkstra 要求所有邊權重非負；原圖含負權重邊時直接回傳空圖與 false。
func (g *Graph) DijkstraShortPath(start *Node) (*Graph, bool) {
	if g == nil || len(g.nodes) == 0 || start == nil || !g.nodeMap[start] || g.hasNegativeEdge() {
		return NewGraph(0, nil), false
	}

	g.ResetVisited()
	defer g.ResetVisited()

	spt := NewGraph(0, nil)

	minH := &MinHeap{}
	heap.Init(minH)
	heap.Push(minH, NewEdge(nil, start, 0))

	for minH.Len() > 0 {
		edge := heap.Pop(minH).(*Edge)

		if edge.to.visited {
			continue
		}
		edge.to.visited = true

		// Lazy Clone 目前出隊的最短路徑節點加入 spt
		cloneToNode := edge.to.Clone()
		cloneToNode.weight = edge.weight
		spt.AddNode(cloneToNode)

		// 若存在前驅邊，將邊加入生成樹中
		if edge.from != nil {
			spt.AddEdge(NewEdge(edge.from, cloneToNode, cloneToNode.weight-edge.from.weight))
		}

		for _, edge2 := range edge.to.edges {
			if edge2 == nil || edge2.to == nil || edge2.to.visited {
				continue
			}

			heap.Push(minH, NewEdge(cloneToNode, edge2.to, edge.weight+edge2.weight))
		}
	}

	isSpanning := spt.IsSpanningTree() && len(spt.nodes) == len(g.nodes)
	return spt, isSpanning
}

func (g *Graph) hasNegativeEdge() bool {
	for _, e := range g.edges {
		if e != nil && e.weight < 0 {
			return true
		}
	}
	return false
}

// ShortestPath 依據起點與終點回傳最短路徑上的節點序列與累積總權重。
// 若無法到達或原圖含負權重邊則回傳 (nil, -1, false)。
func (g *Graph) ShortestPath(start, target *Node) ([]*Node, int, bool) {
	if g == nil || start == nil || target == nil {
		return nil, -1, false
	}

	spt, _ := g.DijkstraShortPath(start)
	var targetClone *Node
	for _, n := range spt.nodes {
		if n.id == target.id {
			targetClone = n
			break
		}
	}

	if targetClone == nil {
		return nil, -1, false
	}

	// 建立反向父節點索引以回溯起點（spt.edges 每條邊 from 為前驅父節點，to 為子節點）
	prevMap := make(map[*Node]*Node, len(spt.edges))
	for _, edge := range spt.edges {
		if edge != nil {
			prevMap[edge.to] = edge.from
		}
	}

	var path []*Node
	curr := targetClone
	origMapByID := make(map[int]*Node, len(g.nodes))
	for _, n := range g.nodes {
		origMapByID[n.id] = n
	}

	for curr != nil {
		path = append(path, origMapByID[curr.id])
		if curr.id == start.id {
			break
		}
		curr = prevMap[curr]
	}

	for i, j := 0, len(path)-1; i < j; i, j = i+1, j-1 {
		path[i], path[j] = path[j], path[i]
	}

	return path, targetClone.weight, true
}
