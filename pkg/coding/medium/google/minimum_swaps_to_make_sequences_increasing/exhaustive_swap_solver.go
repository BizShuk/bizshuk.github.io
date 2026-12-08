package main

import (
	"math"
	"math/bits"
)

// ExhaustiveSwapSolver [Exhaustive Swap Search] enumerates every swap mask; it is the naive baseline used to cross-check the DP.
type ExhaustiveSwapSolver struct{}

// NewExhaustiveSwapSolver creates an ExhaustiveSwapSolver.
func NewExhaustiveSwapSolver() *ExhaustiveSwapSolver {
	return &ExhaustiveSwapSolver{}
}

// Solve [Exhaustive Swap Search] returns the minimum swap count, or -1 when no mask works. Only for len <= 20.
func (e *ExhaustiveSwapSolver) Solve(sequenceA, sequenceB []int) int {
	length := len(sequenceA)
	best := math.MaxInt
	for swapMask := 0; swapMask < 1<<length; swapMask++ {
		if e.isIncreasing(sequenceA, sequenceB, swapMask) {
			best = min(best, bits.OnesCount(uint(swapMask)))
		}
	}
	if best == math.MaxInt {
		return -1
	}
	return best
}

// [Increasing Sequence Validation]
func (e *ExhaustiveSwapSolver) isIncreasing(sequenceA, sequenceB []int, swapMask int) bool {
	valueAt := func(position int) (int, int) {
		if swapMask>>position&1 == 1 {
			return sequenceB[position], sequenceA[position]
		}
		return sequenceA[position], sequenceB[position]
	}
	prevA, prevB := valueAt(0)
	for position := 1; position < len(sequenceA); position++ {
		currA, currB := valueAt(position)
		if currA <= prevA || currB <= prevB {
			return false
		}
		prevA, prevB = currA, currB
	}
	return true
}
