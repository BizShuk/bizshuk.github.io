package main

// Span [Subarray Span Tracking] is a contiguous subarray nums[Start..End] (inclusive) and its sum.
type Span struct {
	Start, End, Sum int
}

// NewSpan builds the one-element span nums[startIndex..startIndex].
func NewSpan(startIndex, value int) Span {
	return Span{Start: startIndex, End: startIndex, Sum: value}
}

// Extend [Subarray Span Tracking] appends nums[endIndex] = value to the span.
func (span Span) Extend(endIndex, value int) Span {
	return Span{Start: span.Start, End: endIndex, Sum: span.Sum + value}
}
