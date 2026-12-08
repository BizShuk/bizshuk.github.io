package main

// MaxSlidingWindow returns the maximum value for each window of size windowSize.
func MaxSlidingWindow(nums []int, windowSize int) []int {
	if len(nums) == 0 || windowSize <= 0 || windowSize > len(nums) {
		return nil
	}

	result := make([]int, 0, len(nums)-windowSize+1)
	deque := make([]int, 0, windowSize)

	for right, currentVal := range nums {
		if len(deque) > 0 && deque[0] <= right-windowSize {
			deque = deque[1:]
		}
		for len(deque) > 0 && nums[deque[len(deque)-1]] <= currentVal {
			deque = deque[:len(deque)-1]
		}
		deque = append(deque, right)
		if right >= windowSize-1 {
			result = append(result, nums[deque[0]])
		}
	}
	return result
}
