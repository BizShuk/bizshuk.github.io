package main

import "fmt"

// Example_integration demonstrates Trie insertion and prefix querying across card prefixes.
func Example_integration() {
	bankA_BINs := []int{1, 10, 100}
	acquirerPrefixes := []int{1000}

	// 1. Direct DigitTrie component usage
	trie := NewDigitTrie()
	for _, bin := range bankA_BINs {
		trie.Insert(bin)
	}

	directMatch := trie.LongestPrefixLength(acquirerPrefixes[0])
	fmt.Printf("Direct Trie match for %d: %d digits\n", acquirerPrefixes[0], directMatch)

	// Output:
	// Direct Trie match for 1000: 3 digits
}
