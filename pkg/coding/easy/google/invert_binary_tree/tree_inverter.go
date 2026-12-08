package main

import ds "coding/pkg/data_structure"

// TreeInverter [Tree Inversion Strategy] defines the abstraction for inverting a binary tree.
type TreeInverter interface {
	Invert(root *ds.TreeNode[int]) *ds.TreeNode[int]
}
