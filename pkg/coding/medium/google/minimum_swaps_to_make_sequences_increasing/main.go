package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration walks the keep/swap state machine.
func Example_integration() {
	sequenceA := []int{1, 3, 5, 4}
	sequenceB := []int{1, 2, 3, 7}

	stateDP := NewSwapStateDP()
	for prevIndex := 0; prevIndex+1 < len(sequenceA); prevIndex++ {
		transition := NewPairTransition(sequenceA, sequenceB, prevIndex)
		stateDP.Advance(transition)
		fmt.Printf("i=%d inOrder=%v crossOrder=%v keep=%d swap=%d\n",
			prevIndex+1, transition.InOrder(), transition.CrossOrder(), stateDP.Keep(), stateDP.Swap())
	}

	fmt.Printf("Exhaustive: %d\n", NewExhaustiveSwapSolver().Solve(sequenceA, sequenceB))

	// Output:
	// i=1 inOrder=true crossOrder=true keep=0 swap=1
	// i=2 inOrder=true crossOrder=false keep=0 swap=2
	// i=3 inOrder=false crossOrder=true keep=2 swap=1
	// Exhaustive: 1
}
