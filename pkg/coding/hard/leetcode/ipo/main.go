package main

import (
	"fmt"
)

func main() {
	Example_integration()
}

// Example_integration 展示 ProjectPool 依資本門檻過濾解鎖並由 MaxHeap 獲取最大利潤之過程
func Example_integration() {
	profits := []int{1, 2, 3}
	capitals := []int{0, 1, 1}
	result := FindMaximizedCapital(2, 0, profits, capitals)
	fmt.Printf("Initial Capital: 0, Profits: %v, Capitals: %v -> Maximized Capital: %d\n", profits, capitals, result)

	unaffordable := FindMaximizedCapital(1, 0, []int{10}, []int{5})
	fmt.Printf("Unaffordable project -> Capital: %d\n", unaffordable)

	// Output:
	// Initial Capital: 0, Profits: [1 2 3], Capitals: [0 1 1] -> Maximized Capital: 4
	// Unaffordable project -> Capital: 0
}
