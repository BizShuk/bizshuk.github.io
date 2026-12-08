package main

import (
	"fmt"
)

func main() {
	Example_integration()
}

// Example_integration 展示 RankAssigner 依序提取最大分數並回填原始名次之過程
func Example_integration() {
	scores := []int{10, 3, 8, 9, 4}
	assigner := NewRankAssigner(scores)
	ranks := assigner.AssignRanks()
	fmt.Printf("Scores: %v -> Ranks: %v\n", scores, ranks)

	// Output:
	// Scores: [10 3 8 9 4] -> Ranks: [Gold Medal 5 Bronze Medal Silver Medal 4]
}
