package backtrack

// SubsetGenerator 實作冪集回溯生成演算法（Subsets / Power Set）。
//
// 演算法核心概念（High-Level Explanation）：
//  1. 前綴延伸枚舉：在走訪路徑的每一個遞迴節點上，將當前構建出的子集加入解答集。
//  2. 順序向後擴展：每次遞迴僅自前次選取位置之後（startIndex）繼續選擇下一個元素，
//     天然杜絕重複組合，遍歷二元決策樹以產生全部 2^N 個可能子集。
//
// 時間複雜度：O(N * 2^N)，額外空間複雜度為遞迴呼叫堆疊 O(N)。
type SubsetGenerator[T any] struct{}

// NewSubsetGenerator creates a new SubsetGenerator.
func NewSubsetGenerator[T any]() *SubsetGenerator[T] {
	return &SubsetGenerator[T]{}
}

// Generate returns all subsets of elements, including the empty set.
func (generator *SubsetGenerator[T]) Generate(elements []T) [][]T {
	allSubsets := make([][]T, 0)
	currentSubset := make([]T, 0, len(elements))

	generator.backtrack(elements, 0, currentSubset, &allSubsets)
	return allSubsets
}

func (generator *SubsetGenerator[T]) backtrack(
	elements []T,
	startIndex int,
	currentSubset []T,
	allSubsets *[][]T,
) {
	copiedSnapshot := make([]T, len(currentSubset))
	copy(copiedSnapshot, currentSubset)
	*allSubsets = append(*allSubsets, copiedSnapshot)

	for currentIndex := startIndex; currentIndex < len(elements); currentIndex++ {
		currentSubset = append(currentSubset, elements[currentIndex])
		generator.backtrack(elements, currentIndex+1, currentSubset, allSubsets)
		currentSubset = currentSubset[:len(currentSubset)-1]
	}
}
