package main

// Merger [Greedy Interval Sweep] sweeps intervals sorted by start into non-overlapping blocks.
// Every block except the last is final; only the last can still grow.
type Merger struct {
	blocks []Interval
}

// NewMerger returns an empty merger sized for capacity intervals.
func NewMerger(capacity int) *Merger {
	return &Merger{blocks: make([]Interval, 0, capacity)}
}

// Add [Greedy Interval Sweep] folds next into the open block, or opens a new block when they do not overlap.
// next must not start before any interval added earlier.
func (merger *Merger) Add(next Interval) {
	lastIndex := len(merger.blocks) - 1
	// [Interval Overlap & Merge]
	if lastIndex >= 0 && merger.blocks[lastIndex].Overlaps(next) {
		merger.blocks[lastIndex] = merger.blocks[lastIndex].Extend(next)
		return
	}
	merger.blocks = append(merger.blocks, next)
}

// Result [Greedy Interval Sweep] returns the merged blocks in ascending order.
func (merger *Merger) Result() []Interval {
	return merger.blocks
}
