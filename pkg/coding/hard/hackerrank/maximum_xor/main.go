package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration fills the binary trie once and then answers queries from it.
func Example_integration() {
	trie := NewBinaryTrie()
	for _, v := range []int{0, 1, 2} {
		trie.Insert(v)
	}
	fmt.Println("QueryMaxXOR(3):", trie.QueryMaxXOR(3))
	fmt.Println("QueryMaxXOR(2):", trie.QueryMaxXOR(2))
	// Output:
	// QueryMaxXOR(3): 3
	// QueryMaxXOR(2): 3
}
