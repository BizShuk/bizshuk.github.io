package main

import (
	"fmt"
)

func main() {
	Example_integration()
}

// Example_integration 示範 StoneSmasher 單步碰撞與最後模擬之完整流程
func Example_integration() {
	smasher := NewStoneSmasher([]int{2, 7, 4, 1, 8, 1})
	firstWeight, secondWeight, remainingWeight, destroyed := smasher.SmashStep()
	fmt.Printf("Step 1: smash %d and %d -> remaining %d (destroyed=%v)\n", firstWeight, secondWeight, remainingWeight, destroyed)

	finalWeight := smasher.Simulate()
	fmt.Printf("Remaining stone weight: %d\n", finalWeight)

	// Output:
	// Step 1: smash 8 and 7 -> remaining 1 (destroyed=false)
	// Remaining stone weight: 1
}
