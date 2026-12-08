package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration collects boundary values and scores each removal plan.
func Example_integration() {
	nums := []int{1, 5, 0, 10, 14}

	smallest, largest := NewSinglePassCollector().Collect(nums)
	fmt.Printf("smallest=%v largest=%v\n", smallest, largest)

	evaluator := NewRemovalPlanEvaluator()
	for droppedSmall := 0; droppedSmall < boundarySize; droppedSmall++ {
		fmt.Printf("drop %d small + %d large: %d\n", droppedSmall, boundarySize-1-droppedSmall,
			evaluator.PlanAmplitude(smallest, largest, droppedSmall))
	}

	// Output:
	// smallest=[0 1 5 10] largest=[1 5 10 14]
	// drop 0 small + 3 large: 1
	// drop 1 small + 2 large: 4
	// drop 2 small + 1 large: 5
	// drop 3 small + 0 large: 4
}
