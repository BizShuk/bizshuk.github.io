package main

import ds "coding/pkg/data_structure/linked_list"

// Splicer [Sentinel List Splicing] builds a list out of existing nodes. The sentinel head means the
// first append needs no special case.
type Splicer struct {
	sentinel ds.ListNode[int]
	tail     *ds.ListNode[int]
}

// NewSplicer returns an empty splicer whose tail is its sentinel.
func NewSplicer() *Splicer {
	splicer := &Splicer{}
	splicer.tail = &splicer.sentinel
	return splicer
}

// Append [Node Splicing] links node after the current tail and makes it the new tail.
func (splicer *Splicer) Append(node *ds.ListNode[int]) {
	splicer.tail.Next = node
	splicer.tail = node
}

// Attach [Remainder Attachment] links an entire remaining run directly after the tail.
func (splicer *Splicer) Attach(rest *ds.ListNode[int]) {
	splicer.tail.Next = rest
}

// Head returns the spliced list, stripping the sentinel.
func (splicer *Splicer) Head() *ds.ListNode[int] {
	return splicer.sentinel.Next
}
