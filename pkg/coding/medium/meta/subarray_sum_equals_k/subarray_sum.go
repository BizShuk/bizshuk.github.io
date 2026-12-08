package main

// SubarraySum counts contiguous subarrays whose elements sum to targetSum.
func SubarraySum(nums []int, targetSum int) int {
	prefixCount := map[int]int{0: 1}
	runningSum := 0
	totalMatches := 0

	for _, val := range nums {
		runningSum += val
		totalMatches += prefixCount[runningSum-targetSum]
		prefixCount[runningSum]++
	}
	return totalMatches
}
