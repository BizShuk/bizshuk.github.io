package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates direct usage of ScheduleCapacityEvaluator.
func Example_integration() {
	sampleRequests := []int{1, 1}
	evaluator := NewScheduleCapacityEvaluator(2, sampleRequests)

	fmt.Printf("Can complete [1, 1] within horizon 1: %t\n", evaluator.CanCompleteWithinHorizon(1))
	fmt.Printf("Can complete [1, 1] within horizon 2: %t\n", evaluator.CanCompleteWithinHorizon(2))

	// Output:
	// Can complete [1, 1] within horizon 1: false
	// Can complete [1, 1] within horizon 2: true
}
