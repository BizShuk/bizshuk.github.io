package main

// SplitArray minimizes the maximum subarray sum when splitting nums into partitions contiguous parts.
func SplitArray(nums []int, partitions int) int {
	low, high := 0, 0
	for _, val := range nums {
		if val > low {
			low = val
		}
		high += val
	}

	canSplit := func(maxLimit int) bool {
		usedParts := 1
		currentSum := 0
		for _, val := range nums {
			if currentSum+val > maxLimit {
				usedParts++
				currentSum = val
				if usedParts > partitions {
					return false
				}
			} else {
				currentSum += val
			}
		}
		return true
	}

	for low < high {
		mid := low + (high-low)/2
		if canSplit(mid) {
			high = mid
		} else {
			low = mid + 1
		}
	}
	return low
}
