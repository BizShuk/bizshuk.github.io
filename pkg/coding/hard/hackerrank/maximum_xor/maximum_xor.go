package main

import ds "coding/pkg/data_structure/trie"

// BinaryTrie [Binary Trie] supports inserting integers and querying maximum XOR, powered by ds.BinaryTrie.
type BinaryTrie struct {
	trie *ds.BinaryTrie
}

// NewBinaryTrie creates an empty BinaryTrie.
func NewBinaryTrie() *BinaryTrie {
	return &BinaryTrie{
		trie: ds.NewBinaryTrie(),
	}
}

// Insert [Bitwise Trie Insertion] inserts a non-negative integer into the Trie.
func (binaryTrie *BinaryTrie) Insert(val int) {
	binaryTrie.trie.Insert(val)
}

// QueryMaxXOR [Bitwise Greedy XOR Search] finds the maximum x ^ val for any x in the Trie.
func (binaryTrie *BinaryTrie) QueryMaxXOR(val int) int {
	return binaryTrie.trie.QueryMaxXOR(val)
}
