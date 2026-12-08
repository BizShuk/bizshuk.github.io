package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration builds a cyclic list with BuildList and runs each
// CycleDetector strategy over it.
func Example_integration() {
	cyclic := BuildList([]int{3, 2, 0, -4}, 1)
	detectors := []struct {
		name string
		impl CycleDetector
	}{
		{"floyd", NewFloydDetector()},
		{"visited set", NewVisitedSetDetector()},
	}
	for _, d := range detectors {
		fmt.Printf("%s on cyclic list: %v\n", d.name, d.impl.HasCycle(cyclic))
	}
	// Output:
	// floyd on cyclic list: true
	// visited set on cyclic list: true
}
