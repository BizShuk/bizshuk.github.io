package main

import ds "coding/data_structure/binary_tree"

// LCAFinder [LCA Resolution] defines the strategy contract for finding Lowest Common Ancestor.
type LCAFinder interface {
	FindLCA(root, nodeP, nodeQ *ds.TreeNode[int]) *ds.TreeNode[int]
}
