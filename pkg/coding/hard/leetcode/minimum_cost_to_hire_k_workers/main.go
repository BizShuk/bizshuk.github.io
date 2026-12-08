package main

import (
	"fmt"
)

func main() {
	Example_integration()
}

// Example_integration 展示 WorkerGroup 依單位比率排序後藉由 MaxHeap 尋找最小成本之過程
func Example_integration() {
	qualities := []int{10, 20, 5}
	wages := []int{70, 50, 30}
	minCost := NewWorkerGroup(qualities, wages, 2).ComputeMinimumCost()
	fmt.Printf("Qualities: %v, Wages: %v, Required: 2 -> Minimum Cost: %.2f\n", qualities, wages, minCost)

	singleCost := NewWorkerGroup([]int{10, 20}, []int{50, 70}, 1).ComputeMinimumCost()
	fmt.Printf("Single worker required -> Minimum Cost: %.2f\n", singleCost)

	// Output:
	// Qualities: [10 20 5], Wages: [70 50 30], Required: 2 -> Minimum Cost: 105.00
	// Single worker required -> Minimum Cost: 50.00
}
