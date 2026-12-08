package main

import (
	"cmp"
	"slices"
)

// Interval [Interval Overlap & Merge] is the inclusive range [Start, End].
type Interval struct {
	Start, End int
}

// NewInterval builds an interval from its two bounds.
func NewInterval(start, end int) Interval {
	return Interval{Start: start, End: end}
}

// Overlaps [Interval Overlap & Merge] reports whether next, which starts at or after interval, shares a point with interval.
// Touching ends count as overlapping because both bounds are inclusive.
func (interval Interval) Overlaps(next Interval) bool {
	return next.Start <= interval.End
}

// Extend [Interval Overlap & Merge] returns interval grown to also cover next; a contained next leaves interval unchanged.
func (interval Interval) Extend(next Interval) Interval {
	return Interval{Start: interval.Start, End: max(interval.End, next.End)}
}

// SortByStart [Start-Bound Ordering] orders intervals ascending by start in place.
func SortByStart(intervals []Interval) {
	slices.SortFunc(intervals, func(intervalA, intervalB Interval) int {
		return cmp.Compare(intervalA.Start, intervalB.Start)
	})
}
