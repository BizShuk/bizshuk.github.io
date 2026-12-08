package main

// CoinChange [Unbounded Knapsack DP] calculates the number of ways to make change for amount targetAmount using coins.
// Coins can be used an unlimited number of times.
func CoinChange(targetAmount int, coins []int) int64 {
	if targetAmount < 0 {
		return 0
	}

	// [DP Table Initialization]
	dp := make([]int64, targetAmount+1)
	dp[0] = 1

	// [Unbounded Knapsack DP]
	for _, coin := range coins {
		for currAmount := coin; currAmount <= targetAmount; currAmount++ {
			dp[currAmount] += dp[currAmount-coin]
		}
	}

	return dp[targetAmount]
}
