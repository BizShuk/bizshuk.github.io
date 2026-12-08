package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration fills the trie directly and queries prefix counts.
func Example_integration() {
	trie := NewContactsTrie()
	trie.Add("hack")
	trie.Add("hackerrank")
	fmt.Println("FindCount(hac):", trie.FindCount("hac"))
	fmt.Println("FindCount(hak):", trie.FindCount("hak"))
	// Output:
	// FindCount(hac): 2
	// FindCount(hak): 0
}
