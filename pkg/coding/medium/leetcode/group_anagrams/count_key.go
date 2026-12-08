package main

import "strconv"

// CountKey [Letter Count Signature] signs a word by its a-z letter counts. Linear, but lowercase ASCII only.
type CountKey struct{}

// NewCountKey returns a letter-counting signature policy.
func NewCountKey() CountKey { return CountKey{} }

// Key [Letter Count Signature] encodes the 26 counts as "c0#c1#...#c25"; the separator keeps 1,11 and 11,1 apart.
func (CountKey) Key(word string) string {
	// [Character Frequency Count]
	var counts [26]int
	for i := 0; i < len(word); i++ {
		counts[word[i]-'a']++
	}
	// [Delimited Key Serialization]
	buf := make([]byte, 0, 2*len(counts))
	for _, count := range counts {
		buf = strconv.AppendInt(buf, int64(count), 10)
		buf = append(buf, '#')
	}
	return string(buf)
}
