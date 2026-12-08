package main

import "fmt"

func main() {
	nums := []int{1, 3, -1, -3, 5, 3, 6, 7}
	windowSize := 3
	fmt.Printf("MaxSlidingWindow(%v, %d) = %v\n", nums, windowSize, MaxSlidingWindow(nums, windowSize))
}
