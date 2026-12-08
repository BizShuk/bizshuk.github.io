package main

// EarliestIndex [Earliest Index Lookup] remembers the first position at which each key appeared.
type EarliestIndex struct {
	first map[int]int
}

// NewEarliestIndex [Earliest Index Lookup] returns an index seeded with key 0 at position -1, the
// empty prefix before the array starts.
func NewEarliestIndex() *EarliestIndex {
	return &EarliestIndex{first: map[int]int{0: -1}}
}

// SeenAtLeast [Minimum Gap Subarray Check] reports whether key appeared at least minGap positions before currIndex.
// The first sighting is recorded and never overwritten, which keeps the
// longest candidate span.
func (earliest *EarliestIndex) SeenAtLeast(key, currIndex, minGap int) bool {
	prevIndex, ok := earliest.first[key]
	if !ok {
		earliest.first[key] = currIndex
		return false
	}
	return currIndex-prevIndex >= minGap
}
