package main

import ds "coding/pkg/data_structure/trie"

// ContactsTrie [Prefix Trie] manages contacts with prefix count capabilities, powered by ds.Trie.
type ContactsTrie struct {
	trie *ds.Trie
}

// NewContactsTrie creates an empty ContactsTrie.
func NewContactsTrie() *ContactsTrie {
	return &ContactsTrie{
		trie: ds.NewTrie(),
	}
}

// Add [Prefix Trie] inserts a contact name into the Trie.
func (contactsTrie *ContactsTrie) Add(word string) {
	contactsTrie.trie.Insert(word)
}

// FindCount [Prefix Trie] returns the number of contacts starting with prefix.
func (contactsTrie *ContactsTrie) FindCount(prefix string) int {
	return contactsTrie.trie.FindCount(prefix)
}
