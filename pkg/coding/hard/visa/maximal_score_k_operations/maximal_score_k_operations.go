package main

// MaxScoreKOperations [Greedy K-Operations Score] computes the maximum score obtainable after applying exactly k operations
// using dynamic priority extraction and ceiling reduction.
func MaxScoreKOperations(nums []int, k int) int64 {
	if len(nums) == 0 || k <= 0 {
		return 0
	}

	// [Heapify Initialization]
	pool := NewCreditPool(nums)
	var totalScore int64

	for i := 0; i < k; i++ {
		// [Credit Max-Heap]
		maxVal := pool.ExtractMax()
		totalScore += int64(maxVal)

		// [Ceiling Decay & Replenishment] Non-negative integer ceiling division: ceil(x / 3) = (x + 2) / 3
		decayedVal := (maxVal + 2) / 3
		pool.Replenish(decayedVal)
	}

	return totalScore
}
