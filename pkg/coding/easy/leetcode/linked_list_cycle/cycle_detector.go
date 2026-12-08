package main

import ds "coding/pkg/data_structure/linked_list"

// CycleDetector [Cycle Detection Strategy] decides whether walking Next from head ever revisits a node.
type CycleDetector interface {
	HasCycle(head *ds.ListNode[int]) bool
}
