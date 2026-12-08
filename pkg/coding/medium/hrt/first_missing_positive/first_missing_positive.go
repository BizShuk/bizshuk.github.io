package main

// FirstMissingPositive finds the smallest missing positive integer in O(N) time and O(1) space.
func FirstMissingPositive(nums []int) int {
	length := len(nums)
	for idx := 0; idx < length; idx++ {
		for nums[idx] >= 1 && nums[idx] <= length && nums[nums[idx]-1] != nums[idx] {
			targetIdx := nums[idx] - 1
			nums[idx], nums[targetIdx] = nums[targetIdx], nums[idx]
		}
	}

	for idx := 0; idx < length; idx++ {
		if nums[idx] != idx+1 {
			return idx + 1
		}
	}
	return length + 1
}
