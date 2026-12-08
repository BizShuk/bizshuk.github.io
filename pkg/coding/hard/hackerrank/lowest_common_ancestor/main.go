package main

import (
	"fmt"

	ds "coding/pkg/data_structure/binary_tree"
)

func main() {
	Example_integration()
}

// Example_integration builds the binary-lifting table once and then serves the
// three queries that share it: KthAncestor, LCA and Distance.
func Example_integration() {
	//         0
	//       /   \
	//      1     2
	//     / \     \
	//    3   4     5
	//       /
	//      6
	tree := ds.NewTreeLCA(7, [][]int{{0, 1}, {0, 2}, {1, 3}, {1, 4}, {2, 5}, {4, 6}}, 0)

	fmt.Println("KthAncestor(6, 2):", tree.KthAncestor(6, 2))
	fmt.Println("LCA(3, 6):", tree.LCA(3, 6))
	fmt.Println("LCA(3, 5):", tree.LCA(3, 5))
	fmt.Println("Distance(3, 5):", tree.Distance(3, 5))
	// Output:
	// KthAncestor(6, 2): 1
	// LCA(3, 6): 1
	// LCA(3, 5): 0
	// Distance(3, 5): 4
}
