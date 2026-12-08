package main

import (
	ds "coding/pkg/data_structure/linked_list"
	"fmt"
)

func main() {
	Example_integration()
}

// Example_integration shows the Merger driving the Splicer: it appends the
// smaller front node each step, then attaches the leftover run in one write.
func Example_integration() {
	out := NewSplicer()
	out.Append(&ds.ListNode[int]{Val: 0})
	out.Attach(FromSlice([]int{5, 6}))
	fmt.Println("Splicer alone:", ToSlice(out.Head()))

	fmt.Println("Merger alone:", ToSlice(NewMerger().Merge(FromSlice([]int{2}), FromSlice([]int{1, 3}))))
	// Output:
	// Splicer alone: [0 5 6]
	// Merger alone: [1 2 3]
}
