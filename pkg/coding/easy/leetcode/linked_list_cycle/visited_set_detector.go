package main

import ds "coding/pkg/data_structure/linked_list"

// VisitedSetDetector [Visited-Set Cycle Detection] remembers every node walked: O(n) time, O(n) space.
type VisitedSetDetector struct{}

// NewVisitedSetDetector returns a stateless visited-set detector.
func NewVisitedSetDetector() *VisitedSetDetector {
	return &VisitedSetDetector{}
}

// HasCycle [Visited-Set Cycle Detection] reports true at the first node reached twice.
func (VisitedSetDetector) HasCycle(head *ds.ListNode[int]) bool {
	seen := make(map[*ds.ListNode[int]]struct{})
	for currNode := head; currNode != nil; currNode = currNode.Next {
		// [Pointer Identity Lookup]
		if _, exists := seen[currNode]; exists {
			return true
		}
		seen[currNode] = struct{}{}
	}
	return false
}
