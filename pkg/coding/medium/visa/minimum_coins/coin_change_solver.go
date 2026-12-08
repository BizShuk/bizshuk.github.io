package main

// CoinChangeSolver [Unbounded Knapsack DP] solves the unbounded knapsack problem for minimal coin count.
type CoinChangeSolver struct{}

// NewCoinChangeSolver creates a solver instance.
func NewCoinChangeSolver() *CoinChangeSolver {
	return &CoinChangeSolver{}
}

// Solve [Unbounded Knapsack DP] returns the fewest coins needed to make up targetAmount, or -1 if impossible.
func (solver *CoinChangeSolver) Solve(coinDenominations []int, targetAmount int) int {
	if targetAmount <= 0 {
		return 0
	}

	// [DP Table Sentinel Initialization]
	infinitySentinel := targetAmount + 1
	minCoinsDP := make([]int, targetAmount+1)

	for subAmount := 1; subAmount <= targetAmount; subAmount++ {
		minCoinsDP[subAmount] = infinitySentinel
	}

	// [Bottom-Up Transition]
	for subAmount := 1; subAmount <= targetAmount; subAmount++ {
		for _, denomination := range coinDenominations {
			if denomination <= subAmount {
				previousSubAmount := subAmount - denomination
				candidateCoins := minCoinsDP[previousSubAmount] + 1
				if candidateCoins < minCoinsDP[subAmount] {
					minCoinsDP[subAmount] = candidateCoins
				}
			}
		}
	}

	if minCoinsDP[targetAmount] > targetAmount {
		return -1
	}

	return minCoinsDP[targetAmount]
}
