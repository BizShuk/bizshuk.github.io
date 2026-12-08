package main

import (
	"fmt"
)

func main() {
	Example_integration()
}

// Example_integration shows DFSScanner and BFSScanner operating on the binary tree.
func Example_integration() {
	sampleValues := []*int{IntPtr(3), IntPtr(9), IntPtr(20), nil, nil, IntPtr(15), IntPtr(7)}
	root := TreeFromSlice(sampleValues)

	dfsScanner := NewDFSScanner()
	bfsScanner := NewBFSScanner()

	fmt.Printf("DFSScanner depth: %d\n", dfsScanner.MaxDepth(root))
	fmt.Printf("BFSScanner depth: %d\n", bfsScanner.MaxDepth(root))

	// Output:
	// DFSScanner depth: 3
	// BFSScanner depth: 3
}
