package main

// Keyer [Anagram Signature Policy] maps a word to a signature shared by exactly its anagrams.
type Keyer interface {
	Key(word string) string
}

// Grouper [Signature Bucketing] buckets words by signature, keeping groups in first-seen order.
type Grouper struct {
	keyer  Keyer
	index  map[string]int
	groups [][]string
}

// NewGrouper returns an empty grouper that signs words with keyer.
func NewGrouper(keyer Keyer) *Grouper {
	return &Grouper{keyer: keyer, index: map[string]int{}, groups: [][]string{}}
}

// Add [Signature Bucketing] appends word to the group of its signature, opening a new group if unseen.
func (grouper *Grouper) Add(word string) {
	// [Canonical Signature Lookup]
	key := grouper.keyer.Key(word)
	groupIndex, exists := grouper.index[key]
	// [Bucket Allocation & Append]
	if !exists {
		groupIndex = len(grouper.groups)
		grouper.index[key] = groupIndex
		grouper.groups = append(grouper.groups, nil)
	}
	grouper.groups[groupIndex] = append(grouper.groups[groupIndex], word)
}

// Groups [Signature Bucketing] returns the buckets built so far.
func (grouper *Grouper) Groups() [][]string { return grouper.groups }
