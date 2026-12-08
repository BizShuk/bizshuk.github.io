package main

import ds "coding/pkg/data_structure/binary_tree"

// ParentMapFinder [LCA Resolution] finds LCA by maintaining parent pointers and tracing ancestors.
type ParentMapFinder struct{}

// NewParentMapFinder creates an instance of ParentMapFinder.
func NewParentMapFinder() *ParentMapFinder {
	return &ParentMapFinder{}
}

// FindLCA [LCA Resolution] resolves LCA by constructing parent map and computing intersection of ancestor paths.
func (finder *ParentMapFinder) FindLCA(root, nodeP, nodeQ *ds.TreeNode[int]) *ds.TreeNode[int] {
	if root == nil || nodeP == nil || nodeQ == nil {
		return nil
	}

	parentMap := make(map[*ds.TreeNode[int]]*ds.TreeNode[int])
	parentMap[root] = nil

	// [Parent Map Construction] BFS traversal to construct parent pointers until both nodeP and nodeQ are indexed
	queue := []*ds.TreeNode[int]{root}
	for len(queue) > 0 {
		_, hasP := parentMap[nodeP]
		_, hasQ := parentMap[nodeQ]
		if hasP && hasQ {
			break
		}

		currentNode := queue[0]
		queue = queue[1:]

		if currentNode.Left != nil {
			parentMap[currentNode.Left] = currentNode
			queue = append(queue, currentNode.Left)
		}
		if currentNode.Right != nil {
			parentMap[currentNode.Right] = currentNode
			queue = append(queue, currentNode.Right)
		}
	}

	// [Ancestor Path Tracing] Trace ancestors of nodeP into visited set
	visitedAncestors := make(map[*ds.TreeNode[int]]bool)
	currentAncestor := nodeP
	for currentAncestor != nil {
		visitedAncestors[currentAncestor] = true
		currentAncestor = parentMap[currentAncestor]
	}

	// [Ancestor Intersection Lookup] Walk up from nodeQ; first visited ancestor is the LCA
	currentQAncestor := nodeQ
	for currentQAncestor != nil {
		if visitedAncestors[currentQAncestor] {
			return currentQAncestor
		}
		currentQAncestor = parentMap[currentQAncestor]
	}

	return nil
}
