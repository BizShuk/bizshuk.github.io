package main

import "fmt"

func main() {
	scanner := NewHistogramScanner()

	fmt.Printf("LargestRectangleArea([2,1,5,6,2,3]) = %d\n",
		scanner.LargestRectangleArea([]int{2, 1, 5, 6, 2, 3}))
	fmt.Printf("LargestRectangleArea([2,4]) = %d\n",
		scanner.LargestRectangleArea([]int{2, 4}))
	fmt.Printf("LargestRectangleArea([3,3,3]) = %d\n",
		scanner.LargestRectangleArea([]int{3, 3, 3}))
	fmt.Printf("LargestRectangleArea([5]) = %d\n",
		scanner.LargestRectangleArea([]int{5}))
}
