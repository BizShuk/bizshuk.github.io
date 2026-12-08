package data_structure

// UnionFind implements a disjoint-set forest with path halving and union-by-size.
type UnionFind struct {
	parent []int // 每個元素的父節點索引（根節點指向自身）
	size   []int // 各集合的元素數量（Union-by-Size，僅根節點有效）
	sets   int   // 目前互斥集合的總數（Disjoint Set Count）
}

// NewUnionFind allocates room for elementCount elements [0, elementCount).
func NewUnionFind(elementCount int) *UnionFind {
	unionFind := &UnionFind{
		parent: make([]int, elementCount),
		size:   make([]int, elementCount),
		sets:   0,
	}
	for index := range unionFind.parent {
		unionFind.parent[index] = index
		unionFind.size[index] = 1
	}
	return unionFind
}

// InitAll marks all elementCount elements as independent singleton sets.
func (unionFind *UnionFind) InitAll() {
	unionFind.sets = len(unionFind.parent)
}

// Add registers an element as an active singleton set (incrementing set count).
func (unionFind *UnionFind) Add(element int) {
	unionFind.sets++
}

// Find finds the representative root for element with path halving.
func (unionFind *UnionFind) Find(element int) int {
	curr := element
	for unionFind.parent[curr] != curr {
		unionFind.parent[curr] = unionFind.parent[unionFind.parent[curr]]
		curr = unionFind.parent[curr]
	}
	return curr
}

// Union merges sets containing elementA and elementB. Returns true if merged, false if already in same set.
func (unionFind *UnionFind) Union(elementA, elementB int) bool {
	rootA := unionFind.Find(elementA)
	rootB := unionFind.Find(elementB)
	// 若兩元素已具相同根節點，表示已在同一集合，無需合併
	if rootA == rootB {
		return false
	}

	// 依集合大小啟發式合併（Union by size）：確保 rootA 所屬集合較大，將較小的 rootB 掛到 rootA 下以降低樹高
	if unionFind.size[rootA] < unionFind.size[rootB] {
		rootA, rootB = rootB, rootA
	}

	unionFind.parent[rootB] = rootA
	unionFind.size[rootA] += unionFind.size[rootB]
	unionFind.sets--
	return true
}

// Connected checks whether elementA and elementB belong to the same disjoint set.
func (unionFind *UnionFind) Connected(elementA, elementB int) bool {
	return unionFind.Find(elementA) == unionFind.Find(elementB)
}

// Sets returns the current number of disjoint sets.
func (unionFind *UnionFind) Sets() int {
	return unionFind.sets
}

// Size returns the size of the set containing element.
func (unionFind *UnionFind) Size(element int) int {
	return unionFind.size[unionFind.Find(element)]
}
