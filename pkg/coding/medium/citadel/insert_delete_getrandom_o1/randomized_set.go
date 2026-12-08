package main

import "math/rand/v2"

// RandomizedSet supports O(1) average insert, remove, and uniform random sampling.
type RandomizedSet struct {
	values     []int
	indexByVal map[int]int
}

// NewRandomizedSet initializes an empty RandomizedSet.
func NewRandomizedSet() *RandomizedSet {
	return &RandomizedSet{
		indexByVal: make(map[int]int),
	}
}

// Insert adds value if absent and returns true; returns false otherwise.
func (set *RandomizedSet) Insert(value int) bool {
	if _, exists := set.indexByVal[value]; exists {
		return false
	}
	set.indexByVal[value] = len(set.values)
	set.values = append(set.values, value)
	return true
}

// Remove deletes value if present and returns true; returns false otherwise.
func (set *RandomizedSet) Remove(value int) bool {
	targetIdx, exists := set.indexByVal[value]
	if !exists {
		return false
	}
	lastIdx := len(set.values) - 1
	lastVal := set.values[lastIdx]
	set.values[targetIdx] = lastVal
	set.indexByVal[lastVal] = targetIdx
	set.values = set.values[:lastIdx]
	delete(set.indexByVal, value)
	return true
}

// GetRandom returns a uniformly random element from the set.
func (set *RandomizedSet) GetRandom() int {
	return set.values[rand.IntN(len(set.values))]
}
