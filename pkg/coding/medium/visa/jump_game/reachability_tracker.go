package main

// ReachabilityTracker [Greedy Reach Horizon] maintains the forward boundary of reachable nodes.
type ReachabilityTracker struct{}

// NewReachabilityTracker creates a tracker instance.
func NewReachabilityTracker() *ReachabilityTracker {
	return &ReachabilityTracker{}
}

// CanReachDestination [Greedy Reach Horizon] checks if the final index can be reached given hop capacities.
func (tracker *ReachabilityTracker) CanReachDestination(hopCapacities []int) bool {
	arrayLength := len(hopCapacities)
	if arrayLength <= 1 {
		return true
	}

	farthestReachableIndex := 0
	lastIndex := arrayLength - 1

	for currentIndex := 0; currentIndex < arrayLength; currentIndex++ {
		// [Unreachable Dead-Zone Check]
		if currentIndex > farthestReachableIndex {
			return false
		}

		// [Farthest Reach Expansion]
		currentReachLimit := currentIndex + hopCapacities[currentIndex]
		if currentReachLimit > farthestReachableIndex {
			farthestReachableIndex = currentReachLimit
		}

		if farthestReachableIndex >= lastIndex {
			return true
		}
	}

	return farthestReachableIndex >= lastIndex
}
