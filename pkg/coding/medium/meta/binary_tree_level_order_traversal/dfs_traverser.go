package main

import ds "coding/pkg/data_structure/binary_tree"

// DFSTraverser [Level-Order Traversal] extracts tree levels recursively by passing current depth.
type DFSTraverser struct{}

// NewDFSTraverser creates an instance of DFSTraverser.
func NewDFSTraverser() *DFSTraverser {
	return &DFSTraverser{}
}

// Traverse [Level-Order Traversal] returns node values grouped by depth level using DFS recursion.
func (traverser *DFSTraverser) Traverse(root *ds.TreeNode[int]) [][]int {
	if root == nil {
		return [][]int{}
	}

	var resultLevels [][]int

	// [Depth-Indexed DFS Grouping]
	var dfsWalk func(currNode *ds.TreeNode[int], currentDepth int)
	dfsWalk = func(currNode *ds.TreeNode[int], currentDepth int) {
		if currNode == nil {
			return
		}

		if currentDepth == len(resultLevels) {
			resultLevels = append(resultLevels, []int{})
		}
		resultLevels[currentDepth] = append(resultLevels[currentDepth], currNode.Val)

		dfsWalk(currNode.Left, currentDepth+1)
		dfsWalk(currNode.Right, currentDepth+1)
	}

	dfsWalk(root, 0)
	return resultLevels
}
