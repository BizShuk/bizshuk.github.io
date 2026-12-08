package main

import "math"

// RemovalPlanEvaluator [Removal Plan Evaluation] scores every split of three removals between the small and large ends.
type RemovalPlanEvaluator struct{}

// NewRemovalPlanEvaluator creates a RemovalPlanEvaluator.
func NewRemovalPlanEvaluator() *RemovalPlanEvaluator {
	return &RemovalPlanEvaluator{}
}

// PlanAmplitude [Removal Plan Evaluation] returns the amplitude after removing droppedSmall smallest and (3 - droppedSmall) largest values.
func (e *RemovalPlanEvaluator) PlanAmplitude(smallest, largest [boundarySize]int, droppedSmall int) int {
	return largest[droppedSmall] - smallest[droppedSmall]
}

// Best [Removal Plan Evaluation] returns the minimum amplitude over all four removal plans.
func (e *RemovalPlanEvaluator) Best(smallest, largest [boundarySize]int) int {
	best := math.MaxInt
	for droppedSmall := 0; droppedSmall < boundarySize; droppedSmall++ {
		best = min(best, e.PlanAmplitude(smallest, largest, droppedSmall))
	}
	return best
}
