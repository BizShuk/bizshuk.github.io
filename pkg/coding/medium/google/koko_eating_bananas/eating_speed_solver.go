package main

// EatingSpeedSolver [Binary Search on Answer] finds the minimum valid eating throughput.
type EatingSpeedSolver struct{}

// NewEatingSpeedSolver creates a solver for Koko Eating Bananas.
func NewEatingSpeedSolver() *EatingSpeedSolver {
	return &EatingSpeedSolver{}
}

// MinEatingSpeed [Binary Search on Answer] returns the minimum integer speed to finish within guardHours.
func (s *EatingSpeedSolver) MinEatingSpeed(bananaPiles []int, guardHours int) int {
	lowSpeed, highSpeed := 1, 0
	for _, pile := range bananaPiles {
		if pile > highSpeed {
			highSpeed = pile
		}
	}

	// [Monotonic Speed Search] Binary search the answer range [1, maxPile].
	for lowSpeed < highSpeed {
		candidateSpeed := lowSpeed + (highSpeed-lowSpeed)/2
		if s.hoursNeeded(bananaPiles, candidateSpeed) <= guardHours {
			highSpeed = candidateSpeed
		} else {
			lowSpeed = candidateSpeed + 1
		}
	}
	return lowSpeed
}

// hoursNeeded [Feasibility Check] computes total hours required at a fixed eating speed.
func (s *EatingSpeedSolver) hoursNeeded(bananaPiles []int, speed int) int {
	totalHours := 0
	for _, pile := range bananaPiles {
		totalHours += (pile + speed - 1) / speed
	}
	return totalHours
}

// MinEatingSpeed exposes the top-level judge signature.
func MinEatingSpeed(bananaPiles []int, guardHours int) int {
	return NewEatingSpeedSolver().MinEatingSpeed(bananaPiles, guardHours)
}
