package main

import ds "coding/pkg/data_structure/linked_list"

// ListBuilder [Cyclic List Construction] turns the judge's (values, pos) encoding into linked nodes.
type ListBuilder struct {
	nodes []*ds.ListNode[int]
}

// NewListBuilder returns an empty builder sized for capacity nodes.
func NewListBuilder(capacity int) *ListBuilder {
	return &ListBuilder{nodes: make([]*ds.ListNode[int], 0, capacity)}
}

// Append [Node Linking] links a new node with value val after the current tail.
func (builder *ListBuilder) Append(value int) *ListBuilder {
	node := &ds.ListNode[int]{Val: value}
	if len(builder.nodes) > 0 {
		builder.nodes[len(builder.nodes)-1].Next = node
	}
	builder.nodes = append(builder.nodes, node)
	return builder
}

// Build [Cycle Back-Edge Closing] closes a cycle back to node pos (0-indexed); pos == -1 leaves the list acyclic.
func (builder *ListBuilder) Build(pos int) *ds.ListNode[int] {
	if len(builder.nodes) == 0 {
		return nil
	}
	if pos >= 0 && pos < len(builder.nodes) {
		builder.nodes[len(builder.nodes)-1].Next = builder.nodes[pos]
	}
	return builder.nodes[0]
}

// BuildList [Cyclic List Construction] is a helper that appends every value then closes the cycle at pos.
func BuildList(values []int, pos int) *ds.ListNode[int] {
	builder := NewListBuilder(len(values))
	// [Node Linking]
	for _, val := range values {
		builder.Append(val)
	}
	// [Cycle Back-Edge Closing]
	return builder.Build(pos)
}
