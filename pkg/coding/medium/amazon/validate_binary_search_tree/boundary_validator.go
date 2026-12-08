package main

import ds "coding/pkg/data_structure/binary_tree"

// BoundaryValidator [Inherited Range Check] validates BST invariants using inherited lower and upper bounds.
type BoundaryValidator struct{}

// NewBoundaryValidator creates an instance of BoundaryValidator.
func NewBoundaryValidator() *BoundaryValidator {
	return &BoundaryValidator{}
}

// Validate [Inherited Range Check] checks if root satisfies BST property with open interval (lowerBound, upperBound).
func (validator *BoundaryValidator) Validate(root *ds.TreeNode[int]) bool {
	return validator.validateNode(root, nil, nil)
}

// [Inherited Range Check]
func (validator *BoundaryValidator) validateNode(currNode *ds.TreeNode[int], lowerBound, upperBound *int) bool {
	if currNode == nil {
		return true
	}

	if lowerBound != nil && currNode.Val <= *lowerBound {
		return false
	}
	if upperBound != nil && currNode.Val >= *upperBound {
		return false
	}

	nodeVal := currNode.Val
	return validator.validateNode(currNode.Left, lowerBound, &nodeVal) &&
		validator.validateNode(currNode.Right, &nodeVal, upperBound)
}
