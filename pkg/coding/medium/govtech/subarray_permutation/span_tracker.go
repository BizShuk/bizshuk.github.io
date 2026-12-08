package main

import "strings"

// SpanTracker [Contiguous Span Tracking] maps permutation values to indices and checks contiguous span invariants.
type SpanTracker struct{}

// NewSpanTracker constructs a SpanTracker.
func NewSpanTracker() *SpanTracker {
	return &SpanTracker{}
}

// BuildPositionIndex [Value-to-Index Mapping] returns a 1-indexed slice mapping value -> index in permutation.
func (s *SpanTracker) BuildPositionIndex(permutation []int) []int {
	posByVal := make([]int, len(permutation)+1)
	for i := 0; i < len(permutation); i++ {
		val := permutation[i]
		if val >= 1 && val <= len(permutation) {
			posByVal[val] = i
		}
	}
	return posByVal
}

// EvaluateAllLengths [Contiguous Span Tracking] returns a binary string indicating for each k in 1..N whether 1..k form a contiguous subarray.
func (s *SpanTracker) EvaluateAllLengths(permutation []int) string {
	totalCount := len(permutation)
	if totalCount == 0 {
		return ""
	}
	// [Value-to-Index Mapping]
	posByVal := s.BuildPositionIndex(permutation)

	var result strings.Builder
	result.Grow(totalCount)

	// [Incremental Span Expansion]
	minIdx := totalCount
	maxIdx := -1
	for targetLen := 1; targetLen <= totalCount; targetLen++ {
		idx := posByVal[targetLen]
		if idx < minIdx {
			minIdx = idx
		}
		if idx > maxIdx {
			maxIdx = idx
		}
		if maxIdx-minIdx+1 == targetLen {
			result.WriteByte('1')
		} else {
			result.WriteByte('0')
		}
	}
	return result.String()
}
