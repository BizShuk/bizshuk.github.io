package data_structure

const defaultTreeLCAMaxLog = 20

// TreeLCA represents a tree structured with Binary Lifting for O(log N) LCA and distance queries.
type TreeLCA struct {
	nodeCount int
	maxLog    int
	depth     []int
	up        [][]int
	adj       [][]int
}

// NewTreeLCA constructs the Binary Lifting tree structure from an undirected edge list.
// nodeCount is the total number of nodes (0-indexed).
// edges is a slice of [nodeA, nodeB] pairs.
func NewTreeLCA(nodeCount int, edges [][]int, rootNode int) *TreeLCA {
	tree := &TreeLCA{
		nodeCount: nodeCount,
		maxLog:    defaultTreeLCAMaxLog,
		depth:     make([]int, nodeCount),
		up:        make([][]int, nodeCount),
		adj:       make([][]int, nodeCount),
	}

	for nodeIndex := 0; nodeIndex < nodeCount; nodeIndex++ {
		tree.up[nodeIndex] = make([]int, tree.maxLog)
	}

	for _, edge := range edges {
		nodeA, nodeB := edge[0], edge[1]
		tree.adj[nodeA] = append(tree.adj[nodeA], nodeB)
		tree.adj[nodeB] = append(tree.adj[nodeB], nodeA)
	}

	// DFS to compute depth and immediate parent up[currNode][0]
	var dfs func(currNode, parentNode, currDepth int)
	dfs = func(currNode, parentNode, currDepth int) {
		tree.depth[currNode] = currDepth
		tree.up[currNode][0] = parentNode

		for step := 1; step < tree.maxLog; step++ {
			tree.up[currNode][step] = tree.up[tree.up[currNode][step-1]][step-1]
		}

		for _, neighborNode := range tree.adj[currNode] {
			// 避免沿著無向邊走回父節點造成無窮遞迴
			if neighborNode != parentNode {
				dfs(neighborNode, currNode, currDepth+1)
			}
		}
	}

	dfs(rootNode, rootNode, 0)
	return tree
}

// KthAncestor returns the stepCount-th ancestor of targetNode, or -1 if outside tree boundary.
func (tree *TreeLCA) KthAncestor(targetNode, stepCount int) int {
	// 若欲向上跳躍步數超過當前節點深度，表示超出根節點範圍
	if stepCount > tree.depth[targetNode] {
		return -1
	}

	currNode := targetNode
	for bitIndex := 0; bitIndex < tree.maxLog; bitIndex++ {
		// 檢查 stepCount 的第 bitIndex 位元是否為 1；若是則向上跳躍 2^bitIndex 步
		if (stepCount>>bitIndex)&1 == 1 {
			currNode = tree.up[currNode][bitIndex]
		}
	}
	return currNode
}

// LCA finds the lowest common ancestor of nodeA and nodeB in O(log N).
func (tree *TreeLCA) LCA(nodeA, nodeB int) int {
	// 確保 nodeA 深度不小於 nodeB，便於後續單向對齊深度
	if tree.depth[nodeA] < tree.depth[nodeB] {
		nodeA, nodeB = nodeB, nodeA
	}

	// Lift nodeA to the same depth as nodeB
	depthDiff := tree.depth[nodeA] - tree.depth[nodeB]
	for bitIndex := 0; bitIndex < tree.maxLog; bitIndex++ {
		// 依據深度差 depthDiff 的二進位表示，將較深的 nodeA 向上提升至與 nodeB 相同深度
		if (depthDiff>>bitIndex)&1 == 1 {
			nodeA = tree.up[nodeA][bitIndex]
		}
	}

	// 若深度對齊後兩節點重合，代表較淺的 nodeB 原本即為 nodeA 的祖先
	if nodeA == nodeB {
		return nodeA
	}

	// Lift both nodes simultaneously up to the level just below LCA
	for step := tree.maxLog - 1; step >= 0; step-- {
		// 若向上跳躍 2^step 步後兩者祖先不同，表示 LCA 仍在更高層，可安全同步向上跳躍
		if tree.up[nodeA][step] != tree.up[nodeB][step] {
			nodeA = tree.up[nodeA][step]
			nodeB = tree.up[nodeB][step]
		}
	}

	return tree.up[nodeA][0]
}

// Distance returns the number of edges between nodeA and nodeB along the tree path.
func (tree *TreeLCA) Distance(nodeA, nodeB int) int {
	lcaNode := tree.LCA(nodeA, nodeB)
	return tree.depth[nodeA] + tree.depth[nodeB] - 2*tree.depth[lcaNode]
}
