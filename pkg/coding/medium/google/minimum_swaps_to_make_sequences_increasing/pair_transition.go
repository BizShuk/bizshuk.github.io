package main

// PairTransition [Pair Transition Detection] records which swap-state transitions are legal between two adjacent positions.
type PairTransition struct {
	inOrder    bool // A[i] > A[i-1] && B[i] > B[i-1]: same swap state keeps both sequences increasing
	crossOrder bool // A[i] > B[i-1] && B[i] > A[i-1]: flipped swap state keeps both sequences increasing
}

// NewPairTransition [Pair Transition Detection] derives the legal transitions from position prevIndex to prevIndex+1.
func NewPairTransition(sequenceA, sequenceB []int, prevIndex int) PairTransition {
	currIndex := prevIndex + 1
	return PairTransition{
		inOrder:    sequenceA[currIndex] > sequenceA[prevIndex] && sequenceB[currIndex] > sequenceB[prevIndex],
		crossOrder: sequenceA[currIndex] > sequenceB[prevIndex] && sequenceB[currIndex] > sequenceA[prevIndex],
	}
}

// InOrder [Pair Transition Detection] reports whether the same swap state is legal.
func (p PairTransition) InOrder() bool { return p.inOrder }

// CrossOrder [Pair Transition Detection] reports whether the flipped swap state is legal.
func (p PairTransition) CrossOrder() bool { return p.crossOrder }
