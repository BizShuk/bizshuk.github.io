package main

import "fmt"

func main() {
	arr1 := []int{1, 10, 100}
	arr2 := []int{1000}

	trie := NewDigitTrie()
	for _, number := range arr1 {
		trie.Insert(number)
	}

	maxPrefixLength := 0
	for _, number := range arr2 {
		if prefixLength := trie.LongestPrefixLength(number); prefixLength > maxPrefixLength {
			maxPrefixLength = prefixLength
		}
	}

	fmt.Printf("Longest Common Prefix Length: %d\n", maxPrefixLength)
}
