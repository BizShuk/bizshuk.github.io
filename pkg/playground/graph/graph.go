package graph

type Graph struct {
	// [Topology] feature
	nodes   []*Node
	nodeMap map[*Node]bool
	edges   []*Edge

	// [Union-Find] feature
	numSet int
}

// NewGraph 建立含 n 個頂點 (id 0..n-1) 的無向圖, edges 每筆為 {u, v, weight} 無向邊;
// 端點 id 超出範圍時自動補建頂點.
func NewGraph(n int, edges [][3]int) *Graph {
	g := &Graph{
		nodes:   make([]*Node, 0, n),
		nodeMap: make(map[*Node]bool, n),
		edges:   make([]*Edge, 0, len(edges)),
		numSet:  0,
	}

	nodeMapByID := make(map[int]*Node, n)
	for i := 0; i < n; i++ {
		node := NewNode(i, 0)
		g.nodes = append(g.nodes, node)
		g.nodeMap[node] = true
		nodeMapByID[i] = node
		g.numSet++
	}

	for _, edge := range edges {
		fromNode, toNode := nodeMapByID[edge[0]], nodeMapByID[edge[1]]
		if fromNode == nil {
			fromNode = NewNode(edge[0], 0)
			fromNode.parent = fromNode
			g.AddNode(fromNode)
			nodeMapByID[edge[0]] = fromNode
		}
		if toNode == nil {
			toNode = NewNode(edge[1], 0)
			toNode.parent = toNode
			g.AddNode(toNode)
			nodeMapByID[edge[1]] = toNode
		}

		g.AddEdge(NewEdge(fromNode, toNode, edge[2]))
	}

	return g
}

// Union [Union-Find] 合併兩節點所屬的集合（依 size 大小進行 Union-by-Size），
// 若已在同一集合則回傳 false，成功合併則回傳 true 並遞減連通集合數量（numSet）。
func (g *Graph) Union(n1, n2 *Node) bool {
	root1, root2 := n1.FindRoot(), n2.FindRoot()

	if root1 == root2 {
		return false
	}

	if root1.size < root2.size {
		root1, root2 = root2, root1
	}

	root2.parent = root1
	root1.size += root2.size
	g.numSet--

	return true
}

// AddNode 加入節點；若節點已帶有相鄰邊（Adjacency），一併匯入其可達子圖的所有節點與邊，
// 使 g.edges、node.edges 與 numSet 三者保持一致。
func (g *Graph) AddNode(node *Node) {
	if node == nil {
		return
	}
	if g.nodeMap == nil {
		g.nodeMap = make(map[*Node]bool)
	}
	if g.nodeMap[node] {
		return
	}

	g.nodes = append(g.nodes, node)
	g.nodeMap[node] = true

	// [Union-Find]
	g.numSet++
	if node.parent == nil {
		node.parent = node
		node.size = 1
	}

	for _, edge := range node.edges {
		if edge == nil {
			continue
		}
		g.AddNode(edge.to)
		if !g.hasEdge(edge) {
			g.registerEdge(edge)
		}
	}
}

// AddEdge 加入無向邊至圖中，在兩端點各自掛上相鄰邊，並將邊登記至全圖邊集 g.edges。
func (g *Graph) AddEdge(edge *Edge) {
	if edge == nil {
		return
	}
	g.AddNode(edge.from)
	g.AddNode(edge.to)
	if edge.from != nil {
		edge.from.edges = append(edge.from.edges, edge)
	}
	if edge.to != nil && edge.from != nil {
		edge.to.edges = append(edge.to.edges, NewEdge(edge.to, edge.from, edge.weight))
	}
	g.registerEdge(edge)
}

// hasEdge 檢查指定無向邊是否已登記在 g.edges 中（端點不分方向）。
func (g *Graph) hasEdge(edge *Edge) bool {
	if edge == nil || edge.from == nil || edge.to == nil {
		return false
	}
	for _, e := range g.edges {
		if e != nil && e.from != nil && e.to != nil && e.weight == edge.weight {
			if (e.from == edge.from && e.to == edge.to) || (e.from == edge.to && e.to == edge.from) {
				return true
			}
		}
	}
	return false
}

// registerEdge 將已掛在 adjacency 上的邊登記到 g.edges。
func (g *Graph) registerEdge(edge *Edge) {
	g.edges = append(g.edges, edge)

	// [Union-Find]
	if edge.from != nil && edge.to != nil {
		g.Union(edge.from, edge.to)
	}
}

func (g *Graph) ResetVisited() {
	for _, node := range g.nodes {
		node.visited = false
	}
}
