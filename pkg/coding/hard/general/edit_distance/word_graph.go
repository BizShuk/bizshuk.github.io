package main

// WordGraph [Wildcard Word Graph] links words that differ by exactly one letter, via wildcard patterns.
type WordGraph struct {
	buckets map[string][]string
}

// NewWordGraph [Wildcard Word Graph] indexes every distinct word under each of its wildcard patterns.
func NewWordGraph(words []string) *WordGraph {
	wordGraph := &WordGraph{buckets: make(map[string][]string)}
	seen := make(map[string]bool, len(words))
	for _, word := range words {
		if seen[word] {
			continue
		}
		seen[word] = true
		for _, pattern := range patterns(word) {
			wordGraph.buckets[pattern] = append(wordGraph.buckets[pattern], word)
		}
	}
	return wordGraph
}

// Neighbors [Wildcard Word Graph] returns the words one letter away from word.
func (wordGraph *WordGraph) Neighbors(word string) []string {
	var neighbors []string
	for _, pattern := range patterns(word) {
		for _, neighborCandidate := range wordGraph.buckets[pattern] {
			if neighborCandidate != word {
				neighbors = append(neighbors, neighborCandidate)
			}
		}
	}
	return neighbors
}

// patterns [Wildcard Word Graph] turns "hot" into "*ot", "h*t", "ho*".
func patterns(word string) []string {
	out := make([]string, len(word))
	for index := range word {
		out[index] = word[:index] + "*" + word[index+1:]
	}
	return out
}
