package graph

// IsSpanningTree [MST] 判斷當前圖是否構成生成樹。
// 判定條件為：頂點數大於 0、全圖單一連通集合（numSet == 1）且邊數等於頂點數 - 1。
func (g *Graph) IsSpanningTree() bool {
	vCount := len(g.nodes)
	if vCount == 0 {
		return false
	}
	return g.numSet == 1 && len(g.edges) == vCount-1
}

// TotalWeight [MST] 計算並回傳圖中所有邊的權重總和。
func (g *Graph) TotalWeight() int {
	total := 0
	for _, edge := range g.edges {
		if edge != nil {
			total += edge.weight
		}
	}
	return total
}

// IsMST [MST] 驗證候選圖 candidate 是否為當前圖 g 的最小生成樹（Minimum Spanning Tree）。
// 驗證步驟：
// 1. 候選圖頂點數需與原圖一致，且候選圖自身需為合法生成樹（IsSpanningTree()）。
// 2. 候選圖每條邊（以端點 id 與權重比對，不分方向）都必須存在於原圖。
// 3. 原圖需為單一連通圖並能透過 Kruskal 演算法成功取得基準 MST。
// 4. 候選圖的邊權重總和需等於基準 MST 的最小總權重。
func (g *Graph) IsMST(candidate *Graph) bool {
	if g == nil || candidate == nil {
		return false
	}
	if len(candidate.nodes) != len(g.nodes) || !candidate.IsSpanningTree() {
		return false
	}
	if !g.containsEdges(candidate.edges) {
		return false
	}
	mst, isSpanning := g.KruskalMST()
	if !isSpanning {
		return false
	}
	return candidate.TotalWeight() == mst.TotalWeight()
}

// edgeKey 以無向端點 id（小者在前）與權重識別一條邊。
type edgeKey struct {
	u, v, weight int
}

func newEdgeKey(e *Edge) edgeKey {
	u, v := e.from.id, e.to.id
	if u > v {
		u, v = v, u
	}
	return edgeKey{u: u, v: v, weight: e.weight}
}

// containsEdges 判斷 edges 是否為原圖邊的子多重集合（Sub-multiset），重複邊需原圖有相同數量。
func (g *Graph) containsEdges(edges []*Edge) bool {
	available := make(map[edgeKey]int, len(g.edges))
	for _, e := range g.edges {
		if e != nil && e.from != nil && e.to != nil {
			available[newEdgeKey(e)]++
		}
	}
	for _, e := range edges {
		if e == nil || e.from == nil || e.to == nil {
			return false
		}
		k := newEdgeKey(e)
		if available[k] == 0 {
			return false
		}
		available[k]--
	}
	return true
}

// VerifyIsMST [MST] 封裝原圖與候選生成圖之 MST 驗證邏輯。
func VerifyIsMST(origG, candidate *Graph) bool {
	if origG == nil {
		return false
	}
	return origG.IsMST(candidate)
}
