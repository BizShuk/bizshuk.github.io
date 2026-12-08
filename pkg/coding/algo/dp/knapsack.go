package dp

// KnapsackSolver 實作經典背包問題的動態規劃解法（0/1 Knapsack & Unbounded Knapsack）。
//
// 演算法核心概念（High-Level Explanation）：
//  1. 0/1 背包：每項物品至多選取一次。狀態轉移為 dp[i][w] = max(dp[i-1][w], dp[i-1][w-weight[i]] + value[i])。
//     亦可空間壓縮至一維陣列，由後向前倒序遍歷容量，避免當前物品被重複累加。
//  2. 完全背包：每項物品可重複選取無限次。狀態轉移為正序遍歷容量，允許在同一物品決策下多次納入。
//  3. 解答路徑回溯：依據轉移表反推，確認在各容量閾值下具體選取了哪些物品索引。
//
// 時間複雜度：O(N * W)（N 為物品數，W 為背包容量）；額外空間複雜度為 O(N * W) 或一維壓縮 O(W)。
type KnapsackSolver struct{}

// NewKnapsackSolver creates an instance of KnapsackSolver.
func NewKnapsackSolver() *KnapsackSolver {
	return &KnapsackSolver{}
}

// Solve01 solves the 0/1 knapsack problem where each item can be selected at most once.
// Returns the maximum value achievable within capacity, along with the indices of selected items.
func (solver *KnapsackSolver) Solve01(capacity int, weights, values []int) (int, []int) {
	itemCount := len(weights)
	if capacity <= 0 || itemCount == 0 || itemCount != len(values) {
		return 0, []int{}
	}

	// dpTable[itemIndex][weightLimit] stores maximum value achievable using a subset of first itemIndex items
	dpTable := make([][]int, itemCount+1)
	for rowIndex := range dpTable {
		dpTable[rowIndex] = make([]int, capacity+1)
	}

	for itemIndex := 1; itemIndex <= itemCount; itemIndex++ {
		currentWeight := weights[itemIndex-1]
		currentValue := values[itemIndex-1]

		for weightLimit := 0; weightLimit <= capacity; weightLimit++ {
			// Option 1: Do not include current item
			dpTable[itemIndex][weightLimit] = dpTable[itemIndex-1][weightLimit]

			// Option 2: Include current item if weight allows
			if weightLimit >= currentWeight {
				includedValue := dpTable[itemIndex-1][weightLimit-currentWeight] + currentValue
				if includedValue > dpTable[itemIndex][weightLimit] {
					dpTable[itemIndex][weightLimit] = includedValue
				}
			}
		}
	}

	// Backtrack to find selected item indices
	selectedIndices := make([]int, 0)
	remainingCapacity := capacity
	for itemIndex := itemCount; itemIndex > 0; itemIndex-- {
		if dpTable[itemIndex][remainingCapacity] != dpTable[itemIndex-1][remainingCapacity] {
			// Item was selected
			selectedIndex := itemIndex - 1
			selectedIndices = append(selectedIndices, selectedIndex)
			remainingCapacity -= weights[selectedIndex]
		}
	}

	// Reverse selectedIndices to maintain original order
	leftIndex := 0
	rightIndex := len(selectedIndices) - 1
	for leftIndex < rightIndex {
		selectedIndices[leftIndex], selectedIndices[rightIndex] = selectedIndices[rightIndex], selectedIndices[leftIndex]
		leftIndex++
		rightIndex--
	}

	maximumValue := dpTable[itemCount][capacity]
	return maximumValue, selectedIndices
}

// SolveUnbounded solves the unbounded knapsack problem where each item can be selected an infinite number of times.
func (solver *KnapsackSolver) SolveUnbounded(capacity int, weights, values []int) int {
	itemCount := len(weights)
	if capacity <= 0 || itemCount == 0 || itemCount != len(values) {
		return 0
	}

	dpTable := make([]int, capacity+1)

	for currentCapacity := 1; currentCapacity <= capacity; currentCapacity++ {
		for itemIndex := 0; itemIndex < itemCount; itemIndex++ {
			itemWeight := weights[itemIndex]
			itemValue := values[itemIndex]

			if currentCapacity >= itemWeight {
				candidateValue := dpTable[currentCapacity-itemWeight] + itemValue
				if candidateValue > dpTable[currentCapacity] {
					dpTable[currentCapacity] = candidateValue
				}
			}
		}
	}

	return dpTable[capacity]
}
