package main

import ds "coding/pkg/data_structure/linked_list"

// FloydDetector [Floyd Cycle Detection] runs a slow (1 step) and a fast (2 steps) pointer:
// O(n) time, O(1) space.
type FloydDetector struct{}

// NewFloydDetector returns a stateless tortoise-and-hare detector.
func NewFloydDetector() *FloydDetector {
	return &FloydDetector{}
}

// HasCycle [Floyd Cycle Detection] reports true when fast catches slow; false when fast falls off the end.
func (FloydDetector) HasCycle(head *ds.ListNode[int]) bool {
	slow, fast := head, head
	for fast != nil && fast.Next != nil {
		// [Two-Speed Pointer Advance]
		slow, fast = slow.Next, fast.Next.Next
		// [Meeting Point Check]
		if slow == fast {
			return true
		}
	}
	return false
}
