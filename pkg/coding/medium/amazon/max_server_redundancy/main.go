package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates the step-by-step scanning of server states,
// delta tracking, and redundancy tracking using DeltaScanner and RedundancyTracker.
func Example_integration() {
	serverStates := "1001"

	// Step 1: Push through DeltaScanner to see raw net deltas
	scanner := NewDeltaScanner()
	for serverIndex := 0; serverIndex < len(serverStates); serverIndex++ {
		scanner.Push(serverStates[serverIndex])
	}
	fmt.Println("Initial ON count:", scanner.InitialOnCount())
	fmt.Println("Min delta:", scanner.MinDelta())
	fmt.Println("Max delta:", scanner.MaxDelta())

	// Step 2: RedundancyTracker computes UpperBound, LowerBound, and DistinctCount
	tracker := NewRedundancyTracker()
	tracker.ProcessString(serverStates)
	fmt.Println("Baseline ON count:", tracker.BaselineOnCount())
	fmt.Println("LowerBound (Min ON):", tracker.LowerBound())
	fmt.Println("UpperBound (Max ON):", tracker.UpperBound())
	fmt.Println("DistinctCount (Upper - Lower + 1):", tracker.MaxRedundancy())

	minOperational, maxOperational := tracker.OperationalRange()
	fmt.Printf("Operational range: [%d, %d]\n", minOperational, maxOperational)
	fmt.Println("Achievable counts:", tracker.AchievableCounts())
	// Output:
	// Initial ON count: 2
	// Min delta: -1
	// Max delta: 2
	// Baseline ON count: 2
	// LowerBound (Min ON): 1
	// UpperBound (Max ON): 4
	// DistinctCount (Upper - Lower + 1): 4
	// Operational range: [1, 4]
	// Achievable counts: [1 2 3 4]
}
