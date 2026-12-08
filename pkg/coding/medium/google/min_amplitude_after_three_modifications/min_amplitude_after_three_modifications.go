package main

// AmplitudeMinimizer [Amplitude Minimization] composes a BoundaryCollector with the RemovalPlanEvaluator.
type AmplitudeMinimizer struct {
	collector BoundaryCollector
	evaluator *RemovalPlanEvaluator
}

// NewAmplitudeMinimizer creates an AmplitudeMinimizer using the given collector strategy.
func NewAmplitudeMinimizer(collector BoundaryCollector) *AmplitudeMinimizer {
	return &AmplitudeMinimizer{collector: collector, evaluator: NewRemovalPlanEvaluator()}
}

// Minimize [Amplitude Minimization] returns the smallest max-min after at most three modifications.
func (m *AmplitudeMinimizer) Minimize(nums []int) int {
	// [Trivial Base Case]
	if len(nums) <= boundarySize {
		return 0
	}
	// [Boundary Collection]
	smallest, largest := m.collector.Collect(nums)
	// [Removal Plan Evaluation]
	return m.evaluator.Best(smallest, largest)
}
