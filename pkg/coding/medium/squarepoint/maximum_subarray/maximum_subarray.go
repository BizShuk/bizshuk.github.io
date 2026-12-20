package main

import "math"

// MaxSubArray [Dynamic Programming / Kadane's Algorithm] returns the largest
// sum of any contiguous non-empty subarray in nums.
//
// Recurrence:
//
//	dp[i] = max(nums[i], dp[i-1] + nums[i])
//
// If the running sum before i is negative, carrying it forward only reduces
// the total, so start a fresh subarray at nums[i].
//
// Time: O(n), Space: O(1).
func MaxSubArray(nums []int) int {
	curSum := nums[0]
	maxSum := nums[0]

	for _, val := range nums[1:] {
		curSum = max(val, curSum+val)
		maxSum = max(maxSum, curSum)
	}

	return maxSum
}

// MaxSubArrayWithBounds [Kadane's Algorithm + Boundary Tracking] returns
// (maxSum, bestLeft, bestRight) for the contiguous subarray with the largest sum.
//
// Note: curLeft tracks the start of the active window, while bestLeft/bestRight
// are updated only when curSum strictly beats maxSum so a later reset never
// overwrites the best range found so far.
//
// Time: O(n), Space: O(1).
func MaxSubArrayWithBounds(nums []int) (int, int, int) {
	maxSum := math.MinInt
	curSum := 0
	curLeft, bestLeft, bestRight := 0, 0, 0

	for right, val := range nums {
		// Compare: start fresh at right vs. extend previous subarray
		if val > curSum+val { // equivalent to: curSum < 0
			curSum = val
			curLeft = right
		} else {
			curSum += val
		}

		if curSum > maxSum {
			maxSum = curSum
			bestLeft = curLeft
			bestRight = right
		}
	}

	return maxSum, bestLeft, bestRight
}
