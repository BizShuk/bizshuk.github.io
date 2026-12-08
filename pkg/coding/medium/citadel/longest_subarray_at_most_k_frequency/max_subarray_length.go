package main

// MaxSubarrayLength returns the longest subarray length where each value occurs at most maxFreq times.
func MaxSubarrayLength(nums []int, maxFreq int) int {
	if maxFreq <= 0 || len(nums) == 0 {
		return 0
	}

	freqMap := make(map[int]int)
	left := 0
	bestLen := 0

	for right, val := range nums {
		freqMap[val]++
		for freqMap[val] > maxFreq {
			freqMap[nums[left]]--
			left++
		}
		if windowLen := right - left + 1; windowLen > bestLen {
			bestLen = windowLen
		}
	}
	return bestLen
}
