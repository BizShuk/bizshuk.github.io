package main

import "fmt"

func main() {
	nums := []int{1, 2, 3, -2, 2}
	targetSum := 3
	fmt.Printf("SubarraySum(%v, %d) = %d\n", nums, targetSum, SubarraySum(nums, targetSum))
}
