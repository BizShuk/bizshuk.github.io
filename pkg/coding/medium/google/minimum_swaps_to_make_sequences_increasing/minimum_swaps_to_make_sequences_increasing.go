package main

// MinSwapSolver [Minimum Swap Optimization] composes PairTransition and SwapStateDP into the LC 801 answer.
type MinSwapSolver struct{}

// NewMinSwapSolver creates a MinSwapSolver.
func NewMinSwapSolver() *MinSwapSolver {
	return &MinSwapSolver{}
}

// Solve [Minimum Swap Optimization] returns the minimum number of index swaps that make both sequences strictly increasing.
func (s *MinSwapSolver) Solve(sequenceA, sequenceB []int) int {
	// [Rolling Swap State DP]
	stateDP := NewSwapStateDP()
	for prevIndex := 0; prevIndex+1 < len(sequenceA); prevIndex++ {
		// [Pair Transition Detection]
		stateDP.Advance(NewPairTransition(sequenceA, sequenceB, prevIndex))
	}
	return stateDP.Best()
}
