package main

import (
	"fmt"

	ds "coding/pkg/data_structure/binary_tree"
)

func main() {
	Example_integration()
}

// Example_integration demonstrates BFSLevelFinder and DFSLevelFinder.
func Example_integration() {
	nodeVal := func(value int) *int { return &value }
	root := ds.TreeFromLevelOrder([]*int{
		nodeVal(1), nodeVal(7), nodeVal(0), nodeVal(7), nodeVal(-8), nil, nil,
	})

	bfsFinder := NewBFSLevelFinder()
	fmt.Printf("BFSLevelFinder result: %d\n", bfsFinder.MaxLevelSum(root))

	dfsFinder := NewDFSLevelFinder()
	fmt.Printf("DFSLevelFinder result: %d\n", dfsFinder.MaxLevelSum(root))

	// Output:
	// BFSLevelFinder result: 2
	// DFSLevelFinder result: 2
}
