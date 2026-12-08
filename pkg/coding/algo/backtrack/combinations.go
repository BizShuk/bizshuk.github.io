package backtrack

// CombinationGenerator 實作指定大小 K 的無序組合生成演算法（Combinations C(N, K)）。
//
// 演算法核心概念（High-Level Explanation）：
//  1. 固定遞增索引擴展：從 startIndex 開始依序向後選擇元素加入當前組合，避免相同元素的排列重複。
//  2. 剪枝終止條件：當組合長度累積至 K 時記錄答案並停止深入；若剩餘可用元素數量已不足以填滿 K，
//     則提前中斷後續遞迴分支（Pruning）。
//
// 時間複雜度：O(K * C(N, K))，額外空間複雜度為遞迴呼叫堆疊 O(K)。
type CombinationGenerator[T any] struct{}

// NewCombinationGenerator creates a new CombinationGenerator.
func NewCombinationGenerator[T any]() *CombinationGenerator[T] {
	return &CombinationGenerator[T]{}
}

// Generate returns all combinations of combinationSize elements chosen from elements.
func (generator *CombinationGenerator[T]) Generate(elements []T, combinationSize int) [][]T {
	totalElements := len(elements)
	if combinationSize <= 0 || combinationSize > totalElements {
		return [][]T{}
	}

	allCombinations := make([][]T, 0)
	currentCombination := make([]T, 0, combinationSize)

	generator.backtrack(elements, 0, combinationSize, currentCombination, &allCombinations)
	return allCombinations
}

func (generator *CombinationGenerator[T]) backtrack(
	elements []T,
	startIndex int,
	combinationSize int,
	currentCombination []T,
	allCombinations *[][]T,
) {
	if len(currentCombination) == combinationSize {
		copiedSnapshot := make([]T, len(currentCombination))
		copy(copiedSnapshot, currentCombination)
		*allCombinations = append(*allCombinations, copiedSnapshot)
		return
	}

	// Prune branches where remaining elements are insufficient to complete combinationSize
	remainingNeeded := combinationSize - len(currentCombination)
	for currentIndex := startIndex; currentIndex <= len(elements)-remainingNeeded; currentIndex++ {
		currentCombination = append(currentCombination, elements[currentIndex])
		generator.backtrack(elements, currentIndex+1, combinationSize, currentCombination, allCombinations)
		currentCombination = currentCombination[:len(currentCombination)-1]
	}
}
