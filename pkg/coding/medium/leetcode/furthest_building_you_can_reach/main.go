package main

import (
	"fmt"
)

func main() {
	Example_integration()
}

// Example_integration 展示 ResourceAllocator 如何在爬升中動態將最小落差轉移給磚塊
func Example_integration() {
	reachFurthest := func(buildingHeights []int, brickCount int, ladderCount int) int {
		allocator := NewResourceAllocator(brickCount, ladderCount)
		for idx := 0; idx < len(buildingHeights)-1; idx++ {
			if !allocator.CanAdvance(buildingHeights[idx+1] - buildingHeights[idx]) {
				return idx
			}
		}
		return len(buildingHeights) - 1
	}

	heights := []int{4, 2, 7, 6, 9, 14, 12}
	result := reachFurthest(heights, 5, 1)
	fmt.Printf("Heights: %v, Bricks: 5, Ladders: 1 -> Furthest Building: %d\n", heights, result)

	downhillResult := reachFurthest([]int{10, 5, 2}, 0, 0)
	fmt.Printf("Downhill heights: [10, 5, 2] -> Furthest Building: %d\n", downhillResult)

	// Output:
	// Heights: [4 2 7 6 9 14 12], Bricks: 5, Ladders: 1 -> Furthest Building: 4
	// Downhill heights: [10 5 2] -> Furthest Building: 2
}
