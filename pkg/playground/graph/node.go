package graph

// Node 代表圖頂點（Vertex）或樹節點。
type Node struct {
	// 基本頂點屬性（Basic Properties）
	id     int     // 節點編號（Vertex ID）
	weight int     // 節點權重或代價（Cost / Heuristic）
	edges  []*Edge // 相鄰邊清單（Adjacency List）

	visited bool
	// [Union-Find] feature
	parent *Node // 父節點指標（用於路徑回溯或 Union-Find）
	size   int   // 樹大小或子節點總數（Tree Size / Union-by-Size）
}

// NewNode 建立具有指定 id 與 weight 的 Node。
func NewNode(id, weight int) *Node {
	node := &Node{
		id:      id,
		weight:  weight,
		size:    1,
		visited: false,
	}
	node.parent = node
	return node
}

// Clone 建立頂點副本並賦予 id 與 weight，初始化 size = 1 與 parent 指向自身，不複製相鄰邊（edges）。
func (s *Node) Clone() *Node {
	return NewNode(s.id, s.weight)
}

// FindRoot [Union-Find] 沿 parent 指標向上查找代表節點（root）。
func (s *Node) FindRoot() *Node {
	root := s
	for root != root.parent {
		root = root.parent
	}
	return root
}

// Connected [Union-Find] 判斷兩節點是否屬於同一個集合（具有相同的 root）。
func (s *Node) Connected(node *Node) bool {
	return s.FindRoot() == node.FindRoot()
}

// Size [Union-Find] 取得節點所屬集合的大小（代表節點維護的 size）。
func (s *Node) Size() int {
	return s.FindRoot().size
}
