package main

import ds "coding/pkg/data_structure/binary_tree"

// InOrderValidator [In-Order Monotonic Check] validates BST invariants by verifying strict monotonic order.
type InOrderValidator struct{}

// NewInOrderValidator creates an instance of InOrderValidator.
func NewInOrderValidator() *InOrderValidator {
	return &InOrderValidator{}
}

// Validate [In-Order Monotonic Check] checks BST validity through in-order traversal.
func (validator *InOrderValidator) Validate(root *ds.TreeNode[int]) bool {
	var previousVal *int
	isValid := true

	var inOrderWalk func(currNode *ds.TreeNode[int])
	inOrderWalk = func(currNode *ds.TreeNode[int]) {
		if currNode == nil || !isValid {
			return
		}

		inOrderWalk(currNode.Left)
		if !isValid {
			return
		}

		if previousVal != nil && currNode.Val <= *previousVal {
			isValid = false
			return
		}
		valCopy := currNode.Val
		previousVal = &valCopy

		inOrderWalk(currNode.Right)
	}

	inOrderWalk(root)
	return isValid
}

// ValidateZeroAlloc [In-Order Monotonic Check] checks BST validity through in-order traversal with zero heap allocations.
func (validator *InOrderValidator) ValidateZeroAlloc(root *ds.TreeNode[int]) bool {
	var prevVal int
	hasPrev := false
	return validator.walkInOrder(root, &prevVal, &hasPrev)
}

// [In-Order Monotonic Check]
func (validator *InOrderValidator) walkInOrder(currNode *ds.TreeNode[int], prevVal *int, hasPrev *bool) bool {
	if currNode == nil {
		return true
	}

	if !validator.walkInOrder(currNode.Left, prevVal, hasPrev) {
		return false
	}

	if *hasPrev && currNode.Val <= *prevVal {
		return false
	}
	*prevVal = currNode.Val
	*hasPrev = true

	return validator.walkInOrder(currNode.Right, prevVal, hasPrev)
}
