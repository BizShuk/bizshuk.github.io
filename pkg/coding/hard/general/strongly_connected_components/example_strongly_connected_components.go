package main

import "fmt"

// Example_stronglyConnectedComponents 展示 Tarjan DFS 縮點與 BFS 拓撲排程之整合流程。
func Example_stronglyConnectedComponents() {
	taskCount := 5
	dependencies := [][]int{
		{0, 1},
		{1, 2},
		{2, 0},
		{1, 3},
		{3, 4},
	}
	durations := []int{10, 20, 15, 30, 25}

	result := ScheduleTasksWithCycles(taskCount, dependencies, durations)
	fmt.Printf("SCCs detected: %d\n", len(result.SCCs))
	fmt.Printf("Batch layers count: %d\n", len(result.BatchLayers))
	fmt.Printf("Critical path total duration: %ds\n", result.TotalDuration)
	// Output:
	// SCCs detected: 3
	// Batch layers count: 3
	// Critical path total duration: 100s
}
