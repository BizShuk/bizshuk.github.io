package main

import "strconv"

// DigitTrieNode [Decimal Digit Trie] represents a node in a base-10 digit prefix tree.
type DigitTrieNode struct {
	children [10]*DigitTrieNode
}

// DigitTrie [Decimal Digit Trie] is a prefix tree optimized for decimal digits ('0'-'9').
type DigitTrie struct {
	root *DigitTrieNode
}

// NewDigitTrie creates an initialized DigitTrie with an empty root.
func NewDigitTrie() *DigitTrie {
	return &DigitTrie{
		root: &DigitTrieNode{},
	}
}

// Insert [Decimal Digit Trie Insertion] inserts a positive integer into the digit trie digit-by-digit from left to right.
func (trie *DigitTrie) Insert(number int) {
	if number <= 0 {
		return
	}
	digits := strconv.Itoa(number)
	current := trie.root
	for i := 0; i < len(digits); i++ {
		digitIndex := digits[i] - '0'
		if current.children[digitIndex] == nil {
			current.children[digitIndex] = &DigitTrieNode{}
		}
		current = current.children[digitIndex]
	}
}

// LongestPrefixLength [Decimal Prefix Trie Lookup] finds the maximum matching prefix length between the trie and the given integer.
func (trie *DigitTrie) LongestPrefixLength(number int) int {
	if number <= 0 || trie.root == nil {
		return 0
	}
	digits := strconv.Itoa(number)
	current := trie.root
	matchedLength := 0

	for i := 0; i < len(digits); i++ {
		digitIndex := digits[i] - '0'
		if current.children[digitIndex] == nil {
			break
		}
		matchedLength++
		current = current.children[digitIndex]
	}

	return matchedLength
}
