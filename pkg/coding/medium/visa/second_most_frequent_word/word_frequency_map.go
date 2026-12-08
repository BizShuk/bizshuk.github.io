package main

// WordFrequencyMap [Token Frequency Counting] counts token occurrences in a collection of strings.
type WordFrequencyMap struct{}

// NewWordFrequencyMap creates a frequency counter.
func NewWordFrequencyMap() *WordFrequencyMap {
	return &WordFrequencyMap{}
}

// BuildFrequencyMap [Token Frequency Counting] counts occurrences of each word in the provided slice.
func (counter *WordFrequencyMap) BuildFrequencyMap(words []string) map[string]int {
	frequencies := make(map[string]int, len(words))
	for _, wordToken := range words {
		frequencies[wordToken]++
	}
	return frequencies
}
