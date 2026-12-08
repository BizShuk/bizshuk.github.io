package search

import "cmp"

// QuickSelector 實作霍爾快速選擇演算法（Hoare's QuickSelect）。
//
// 演算法核心概念（High-Level Explanation）：
//  1. 基於劃分之選擇（Partition-based Selection）：利用類似快速排序的分割機制，
//     挑選基準值（Pivot）將陣列劃分為左右兩半，並取得 Pivot 的最終定位索引 pivotIndex。
//  2. 單側遞迴收斂：若 pivotIndex 恰等於目標順序位 k，則直接返回該值；若 k 落在左側，
//     則僅遞迴左子區間；若落在右側，則僅遞迴右子區間（無需對兩側同時處理）。
//
// 時間複雜度：平均 O(N)，最差 O(N^2)；額外空間複雜度為遞迴呼叫堆疊 O(log N)。
type QuickSelector[T cmp.Ordered] struct{}

// NewQuickSelector creates an instance of QuickSelector.
func NewQuickSelector[T cmp.Ordered]() *QuickSelector[T] {
	return &QuickSelector[T]{}
}

// SelectSmallest returns the k-th smallest element from elements (0-indexed).
// For instance, rankIndex = 0 returns the minimum element, and rankIndex = len-1 returns the maximum.
// The input elements slice is not modified; a working copy is used internally.
func (selector *QuickSelector[T]) SelectSmallest(elements []T, rankIndex int) (T, bool) {
	var zeroValue T
	if rankIndex < 0 || rankIndex >= len(elements) {
		return zeroValue, false
	}

	workingCopy := make([]T, len(elements))
	copy(workingCopy, elements)

	leftIndex := 0
	rightIndex := len(workingCopy) - 1

	for leftIndex <= rightIndex {
		if leftIndex == rightIndex {
			return workingCopy[leftIndex], true
		}

		pivotIndex := selector.partition(workingCopy, leftIndex, rightIndex)
		if pivotIndex == rankIndex {
			return workingCopy[pivotIndex], true
		} else if pivotIndex < rankIndex {
			leftIndex = pivotIndex + 1
		} else {
			rightIndex = pivotIndex - 1
		}
	}

	return zeroValue, false
}

// SelectLargest returns the k-th largest element from elements (0-indexed).
// For instance, rankIndex = 0 returns the maximum element.
func (selector *QuickSelector[T]) SelectLargest(elements []T, rankIndex int) (T, bool) {
	var zeroValue T
	if rankIndex < 0 || rankIndex >= len(elements) {
		return zeroValue, false
	}

	convertedSmallestRank := len(elements) - 1 - rankIndex
	return selector.SelectSmallest(elements, convertedSmallestRank)
}

func (selector *QuickSelector[T]) partition(elements []T, leftIndex, rightIndex int) int {
	// Pick middle element as pivot and swap to rightmost position
	middleIndex := leftIndex + (rightIndex-leftIndex)/2
	elements[middleIndex], elements[rightIndex] = elements[rightIndex], elements[middleIndex]

	pivotValue := elements[rightIndex]
	storeIndex := leftIndex

	for scanIndex := leftIndex; scanIndex < rightIndex; scanIndex++ {
		if cmp.Compare(elements[scanIndex], pivotValue) < 0 {
			elements[storeIndex], elements[scanIndex] = elements[scanIndex], elements[storeIndex]
			storeIndex++
		}
	}

	elements[storeIndex], elements[rightIndex] = elements[rightIndex], elements[storeIndex]
	return storeIndex
}
