package main

// RedundancyTracker [Operational Bounds Calculation] computes the operational range and redundancy count
// achievable through at most one interval flip.
//
// Formulation:
// BaselineOnCount = initial '1's
// UpperBound      = BaselineOnCount + MaxDelta (maximum net zero gain)
// LowerBound      = BaselineOnCount + MinDelta (maximum net one loss)
// MaxRedundancy   = UpperBound - LowerBound + 1
type RedundancyTracker struct {
	scanner *DeltaScanner
}

// NewRedundancyTracker creates a new RedundancyTracker instance.
func NewRedundancyTracker() *RedundancyTracker {
	return &RedundancyTracker{
		scanner: NewDeltaScanner(),
	}
}

// ProcessString [Dual Kadane Delta Scan] consumes the server states string and feeds it to the scanner.
func (tracker *RedundancyTracker) ProcessString(serverStates string) {
	for serverIndex := 0; serverIndex < len(serverStates); serverIndex++ {
		tracker.scanner.Push(serverStates[serverIndex])
	}
}

// BaselineOnCount [Baseline Count] returns the count of servers initially operational before any flip.
func (tracker *RedundancyTracker) BaselineOnCount() int {
	return tracker.scanner.InitialOnCount()
}

// UpperBound [Operational Bounds Calculation] returns the maximum operational servers achievable after at most one flip.
func (tracker *RedundancyTracker) UpperBound() int {
	return tracker.BaselineOnCount() + tracker.scanner.MaxDelta()
}

// LowerBound [Operational Bounds Calculation] returns the minimum operational servers achievable after at most one flip.
func (tracker *RedundancyTracker) LowerBound() int {
	return tracker.BaselineOnCount() + tracker.scanner.MinDelta()
}

// MaxRedundancy [Operational Bounds Calculation] returns the number of distinct operational server counts achievable (UpperBound - LowerBound + 1).
func (tracker *RedundancyTracker) MaxRedundancy() int {
	return tracker.UpperBound() - tracker.LowerBound() + 1
}

// OperationalRange [Operational Bounds Calculation] returns the minimum and maximum achievable operational server counts.
func (tracker *RedundancyTracker) OperationalRange() (minOperational int, maxOperational int) {
	return tracker.LowerBound(), tracker.UpperBound()
}

// AchievableCounts [Operational Bounds Calculation] returns all distinct operational server counts in ascending order.
func (tracker *RedundancyTracker) AchievableCounts() []int {
	minOperational := tracker.LowerBound()
	maxOperational := tracker.UpperBound()
	counts := make([]int, 0, maxOperational-minOperational+1)
	for count := minOperational; count <= maxOperational; count++ {
		counts = append(counts, count)
	}
	return counts
}
