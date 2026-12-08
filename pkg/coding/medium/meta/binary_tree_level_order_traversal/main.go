package main

import (
	"fmt"
)

func main() {
	Example_integration()
}

// Example_integration demonstrates QueueTraverser and DFSTraverser extracting levels.
func Example_integration() {
	sampleValues := []*int{IntPtr(3), IntPtr(9), IntPtr(20), nil, nil, IntPtr(15), IntPtr(7)}
	root := TreeFromSlice(sampleValues)

	queueTraverser := NewQueueTraverser()
	dfsTraverser := NewDFSTraverser()

	fmt.Printf("QueueTraverser: %v\n", queueTraverser.Traverse(root))
	fmt.Printf("DFSTraverser: %v\n", dfsTraverser.Traverse(root))

	// Output:
	// QueueTraverser: [[3] [9 20] [15 7]]
	// DFSTraverser: [[3] [9 20] [15 7]]
}
