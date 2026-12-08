package main

import (
	"fmt"
)

func main() {
	Example_integration()
}

// Example_integration shows PostOrderFinder and ParentMapFinder computing LCA.
func Example_integration() {
	sampleValues := []*int{
		IntPtr(3),
		IntPtr(5), IntPtr(1),
		IntPtr(6), IntPtr(2), IntPtr(0), IntPtr(8),
		nil, nil, IntPtr(7), IntPtr(4),
	}

	root := TreeFromSlice(sampleValues)
	node5 := FindNodeByVal(root, 5)
	node1 := FindNodeByVal(root, 1)

	postOrderFinder := NewPostOrderFinder()
	parentMapFinder := NewParentMapFinder()

	lcaPostOrder := postOrderFinder.FindLCA(root, node5, node1)
	lcaParentMap := parentMapFinder.FindLCA(root, node5, node1)

	fmt.Printf("PostOrderFinder LCA(5, 1): %d\n", lcaPostOrder.Val)
	fmt.Printf("ParentMapFinder LCA(5, 1): %d\n", lcaParentMap.Val)

	// Output:
	// PostOrderFinder LCA(5, 1): 3
	// ParentMapFinder LCA(5, 1): 3
}
