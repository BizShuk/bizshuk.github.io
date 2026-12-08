package dp

import "cmp"

// LongestIncreasingSubsequence 實作最長嚴格遞增子序列演算法（LIS，Patience Sorting 貪婪二分法）。
//
// 演算法核心概念（High-Level Explanation）：
// 1. 貪婪維護最小結尾（Tails Array）：維護陣列 tails，其中 tails[k] 代表長度為 k+1 的遞增子序列之最小末端元素值。
// 2. 二分搜尋替換：遍歷輸入元素時，利用二分搜尋在 tails 中找到首個大於或等於當前元素的位置：
//   - 若該元素大於 tails 中所有值，則將其附加至末端，使當前最長遞增長度增加 1。
//   - 若已存在更大值，則以當前較小元素將其取代，提高後續元素銜接之潛力。
//
// 3. 軌跡回溯（可選）：維護前驅節點指標以重建完整的 LIS 序列。
// 時間複雜度：O(N log N)；額外空間複雜度 O(N)。
type LongestIncreasingSubsequence[T cmp.Ordered] struct{}

// NewLIS constructs an instance of LongestIncreasingSubsequence.
func NewLIS[T cmp.Ordered]() *LongestIncreasingSubsequence[T] {
	return &LongestIncreasingSubsequence[T]{}
}

// Length returns the length of the longest strictly increasing subsequence in elements.
func (solver *LongestIncreasingSubsequence[T]) Length(elements []T) int {
	totalElements := len(elements)
	if totalElements <= 1 {
		return totalElements
	}

	tails := make([]T, 0, totalElements)

	for _, currentElement := range elements {
		lowIndex := 0
		highIndex := len(tails)

		// Binary search for insertion point (lower bound for strictly increasing)
		for lowIndex < highIndex {
			midIndex := lowIndex + (highIndex-lowIndex)/2
			if cmp.Compare(tails[midIndex], currentElement) < 0 {
				lowIndex = midIndex + 1
			} else {
				highIndex = midIndex
			}
		}

		if lowIndex == len(tails) {
			tails = append(tails, currentElement)
		} else {
			tails[lowIndex] = currentElement
		}
	}

	return len(tails)
}

// Sequence reconstructs and returns one valid longest strictly increasing subsequence in elements.
func (solver *LongestIncreasingSubsequence[T]) Sequence(elements []T) []T {
	totalElements := len(elements)
	if totalElements <= 1 {
		copiedElements := make([]T, totalElements)
		copy(copiedElements, elements)
		return copiedElements
	}

	tails := make([]T, 0, totalElements)
	tailOriginalIndices := make([]int, 0, totalElements)
	predecessors := make([]int, totalElements)

	for currentElementIndex, currentElement := range elements {
		lowIndex := 0
		highIndex := len(tails)

		for lowIndex < highIndex {
			midIndex := lowIndex + (highIndex-lowIndex)/2
			if cmp.Compare(tails[midIndex], currentElement) < 0 {
				lowIndex = midIndex + 1
			} else {
				highIndex = midIndex
			}
		}

		if lowIndex > 0 {
			predecessors[currentElementIndex] = tailOriginalIndices[lowIndex-1]
		} else {
			predecessors[currentElementIndex] = -1
		}

		if lowIndex == len(tails) {
			tails = append(tails, currentElement)
			tailOriginalIndices = append(tailOriginalIndices, currentElementIndex)
		} else {
			tails[lowIndex] = currentElement
			tailOriginalIndices[lowIndex] = currentElementIndex
		}
	}

	longestLength := len(tails)
	if longestLength == 0 {
		return []T{}
	}

	reconstructed := make([]T, longestLength)
	traceIndex := tailOriginalIndices[longestLength-1]
	for writeIndex := longestLength - 1; writeIndex >= 0; writeIndex-- {
		reconstructed[writeIndex] = elements[traceIndex]
		traceIndex = predecessors[traceIndex]
	}

	return reconstructed
}
