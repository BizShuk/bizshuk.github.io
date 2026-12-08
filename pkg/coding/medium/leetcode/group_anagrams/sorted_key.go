package main

import "slices"

// SortedKey [Sorted Rune Signature] signs a word by its runes in ascending order. Works for any alphabet.
type SortedKey struct{}

// NewSortedKey returns a rune-sorting signature policy.
func NewSortedKey() SortedKey { return SortedKey{} }

// Key [Sorted Rune Signature] returns the word's runes sorted, so all anagrams share one key.
func (SortedKey) Key(word string) string {
	runes := []rune(word)
	slices.Sort(runes)
	return string(runes)
}
