package main

// FindMaximizedCapital [Capital Maximization] 尋找完成至多 maxProjectCount 個專案後所能獲得之最大最終資本
func FindMaximizedCapital(maxProjectCount int, initialCapital int, projectProfits []int, projectCapitals []int) int {
	// [Capital Order Sorting]
	pool := NewProjectPool(projectProfits, projectCapitals)
	currentCapital := initialCapital

	for round := 0; round < maxProjectCount; round++ {
		// [Capital Threshold Unlocking] 1. 解鎖所有以當前資本能啟動的專案
		pool.UnlockAffordable(currentCapital)

		// [Greedy Profit Max-Heap] 2. 若無可用專案可投，提前結束
		if !pool.HasAvailableProject() {
			break
		}

		// [Greedy Profit Max-Heap] 3. 貪婪選取最大利潤專案投資，利潤滾入資本
		bestProfit := pool.PopMaxProfit()
		currentCapital += bestProfit
	}

	return currentCapital
}
