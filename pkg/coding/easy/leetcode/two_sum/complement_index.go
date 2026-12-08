package main

// ComplementIndex [Complement Lookup] remembers the first index at which each value was seen.
type ComplementIndex struct {
	first map[int]int
}

// NewComplementIndex returns an empty index sized for about capacity values.
func NewComplementIndex(capacity int) *ComplementIndex {
	return &ComplementIndex{first: make(map[int]int, capacity)}
}

// Find [Complement Lookup] reports the first index recorded for value.
func (index *ComplementIndex) Find(value int) (int, bool) {
	firstIndex, exists := index.first[value]
	return firstIndex, exists
}

// Record [First-Index Recording] stores index for value unless an earlier index is already kept.
func (index *ComplementIndex) Record(value, recordedIndex int) {
	if _, exists := index.first[value]; !exists {
		index.first[value] = recordedIndex
	}
}
