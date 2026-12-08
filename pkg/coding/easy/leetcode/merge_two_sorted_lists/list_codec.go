package main

import ds "coding/pkg/data_structure/linked_list"

// FromSlice [Linked List Codec] links values into a new list and returns its head (nil if empty).
func FromSlice(values []int) *ds.ListNode[int] {
	return ds.ListFromSlice(values)
}

// ToSlice [Linked List Codec] reads a list's values in order; an empty list gives an empty slice.
func ToSlice(head *ds.ListNode[int]) []int {
	if head == nil {
		return []int{}
	}
	return head.ToSlice()
}
