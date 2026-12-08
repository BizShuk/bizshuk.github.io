package backtrack

// PermutationGenerator 實作全排列回溯生成演算法（Permutations）。
//
// 演算法核心概念（High-Level Explanation）：
//  1. 深度優先搜尋（DFS）：以決策樹逐層枚舉每個位置應放置的元素。
//  2. 狀態記錄與回溯（State Marking & Backtracking）：使用布林陣列追蹤已被使用的元素；
//     當分支探訪到底（排列長度達到 N）時收集解，隨後在回溯階段撤銷造訪標記以還原現場。
//
// 時間複雜度：O(N * N!)，額外空間複雜度為遞迴呼叫堆疊 O(N)。
type PermutationGenerator[T comparable] struct{}

// NewPermutationGenerator creates a new PermutationGenerator.
func NewPermutationGenerator[T comparable]() *PermutationGenerator[T] {
	return &PermutationGenerator[T]{}
}

// Generate returns all permutations of elements.
func (generator *PermutationGenerator[T]) Generate(elements []T) [][]T {
	totalElements := len(elements)
	if totalElements == 0 {
		return [][]T{}
	}

	allPermutations := make([][]T, 0)
	currentPermutation := make([]T, 0, totalElements)
	usedFlags := make([]bool, totalElements)

	generator.backtrack(elements, usedFlags, currentPermutation, &allPermutations)
	return allPermutations
}

func (generator *PermutationGenerator[T]) backtrack(
	elements []T,
	usedFlags []bool,
	currentPermutation []T,
	allPermutations *[][]T,
) {
	if len(currentPermutation) == len(elements) {
		copiedSnapshot := make([]T, len(currentPermutation))
		copy(copiedSnapshot, currentPermutation)
		*allPermutations = append(*allPermutations, copiedSnapshot)
		return
	}

	for elementIndex := 0; elementIndex < len(elements); elementIndex++ {
		if usedFlags[elementIndex] {
			continue
		}

		usedFlags[elementIndex] = true
		currentPermutation = append(currentPermutation, elements[elementIndex])

		generator.backtrack(elements, usedFlags, currentPermutation, allPermutations)

		currentPermutation = currentPermutation[:len(currentPermutation)-1]
		usedFlags[elementIndex] = false
	}
}
