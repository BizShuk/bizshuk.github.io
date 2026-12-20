package main

// NumSubarrayProductLessThanK [Sliding Window] returns the number of contiguous
// subarrays whose element product is strictly less than k.
// Requires positive integers (nums[i] >= 1) so the window product is monotonic.
func NumSubarrayProductLessThanK(nums []int, k int) int {
	if k <= 1 {
		return 0
	}

	totalCount := 0
	windowProduct := 1
	left := 0

	// [Expand Right, Shrink Left, Count Valid Endings]
	for right, value := range nums {
		windowProduct *= value
		for left <= right && windowProduct >= k {
			windowProduct /= nums[left]
			left++
		}
		// Every subarray ending at right starting in [left..right] has product < k.
		totalCount += right - left + 1
	}

	return totalCount
}
