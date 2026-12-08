package main

import "fmt"

func main() {
	nums := []int{1, 2, 3, 1, 2, 3, 1, 2}
	maxFreq := 2
	fmt.Printf("MaxSubarrayLength(%v, %d) = %d\n", nums, maxFreq, MaxSubarrayLength(nums, maxFreq))
}
