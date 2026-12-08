package main

import "strings"

// AlternatingMerger [Alternating Two-Pointer Merge] interleaves two strings character by character.
type AlternatingMerger struct{}

// NewAlternatingMerger constructs an AlternatingMerger.
func NewAlternatingMerger() *AlternatingMerger {
	return &AlternatingMerger{}
}

// Merge [Alternating Two-Pointer Merge] interleaves primarySeed and secondarySalt, appending any remaining suffix.
func (m *AlternatingMerger) Merge(primarySeed string, secondarySalt string) string {
	// [Buffer Pre-allocation]
	var builder strings.Builder
	builder.Grow(len(primarySeed) + len(secondarySalt))

	minLen := len(primarySeed)
	if len(secondarySalt) < minLen {
		minLen = len(secondarySalt)
	}

	// [Alternating Interleave]
	for i := 0; i < minLen; i++ {
		builder.WriteByte(primarySeed[i])
		builder.WriteByte(secondarySalt[i])
	}

	// [Trailing Suffix Append]
	if len(primarySeed) > minLen {
		builder.WriteString(primarySeed[minLen:])
	}
	if len(secondarySalt) > minLen {
		builder.WriteString(secondarySalt[minLen:])
	}

	return builder.String()
}
