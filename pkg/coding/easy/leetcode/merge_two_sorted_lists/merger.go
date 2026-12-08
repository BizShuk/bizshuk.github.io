package main

import ds "coding/pkg/data_structure/linked_list"

// Merger [Two-Way Sorted Merge] splices two sorted lists into one: O(m+n) time, O(1) extra space.
type Merger struct{}

// NewMerger returns a stateless two-way merger.
func NewMerger() *Merger {
	return &Merger{}
}

// Merge [Two-Way Sorted Merge] repeatedly splices the smaller front node; ties take listA first, so the
// merge is stable. The leftover input is attached as is.
func (Merger) Merge(listA, listB *ds.ListNode[int]) *ds.ListNode[int] {
	out := NewSplicer()
	currA, currB := listA, listB
	// [Node Splicing]
	for currA != nil && currB != nil {
		if currB.Val < currA.Val {
			next := currB.Next
			out.Append(currB)
			currB = next
		} else {
			next := currA.Next
			out.Append(currA)
			currA = next
		}
	}
	// [Remainder Attachment]
	if currA != nil {
		out.Attach(currA)
	} else {
		out.Attach(currB)
	}
	return out.Head()
}
