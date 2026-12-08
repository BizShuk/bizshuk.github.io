package sort

import "cmp"

// MergeSorter 實作穩定合併排序法（Stable Merge Sort）。
//
// 演算法核心概念（High-Level Explanation）：
//  1. 分治拆解（Divide）：將待排序陣列遞迴對半切分，直到子陣列長度為 1（視為已排序）。
//  2. 依序合併（Conquer & Combine）：在遞迴返回時，使用雙指標遍歷左右兩個已排序子區間，
//     依序將較小（或相等）的元素填入輔助緩衝區，確保相同鍵值的元素相對順序不變（穩定性）。
//  3. 寫回原陣列：將合併後的有序區間複製回工作陣列。
//
// 時間複雜度：最佳/最差/平均皆為 O(N log N)，額外空間複雜度為 O(N)。
type MergeSorter[T cmp.Ordered] struct{}

// NewMergeSort constructs a MergeSorter.
func NewMergeSort[T cmp.Ordered]() *MergeSorter[T] {
	return &MergeSorter[T]{}
}

// Sort returns a new slice containing elements sorted in non-decreasing order.
// Merge sort is stable: the relative order of equal elements is preserved.
func (sorter *MergeSorter[T]) Sort(elements []T) []T {
	if len(elements) <= 1 {
		copiedElements := make([]T, len(elements))
		copy(copiedElements, elements)
		return copiedElements
	}

	workingCopy := make([]T, len(elements))
	copy(workingCopy, elements)
	auxiliaryBuffer := make([]T, len(elements))

	sorter.splitAndMerge(workingCopy, auxiliaryBuffer, 0, len(workingCopy)-1)
	return workingCopy
}

func (sorter *MergeSorter[T]) splitAndMerge(elements, auxiliaryBuffer []T, leftIndex, rightIndex int) {
	if leftIndex >= rightIndex {
		return
	}

	midIndex := leftIndex + (rightIndex-leftIndex)/2
	sorter.splitAndMerge(elements, auxiliaryBuffer, leftIndex, midIndex)
	sorter.splitAndMerge(elements, auxiliaryBuffer, midIndex+1, rightIndex)
	sorter.merge(elements, auxiliaryBuffer, leftIndex, midIndex, rightIndex)
}

func (sorter *MergeSorter[T]) merge(elements, auxiliaryBuffer []T, leftIndex, midIndex, rightIndex int) {
	for copyIndex := leftIndex; copyIndex <= rightIndex; copyIndex++ {
		auxiliaryBuffer[copyIndex] = elements[copyIndex]
	}

	leftPointer := leftIndex
	rightPointer := midIndex + 1
	currentDestination := leftIndex

	for leftPointer <= midIndex && rightPointer <= rightIndex {
		// Use <= to ensure stability
		if cmp.Compare(auxiliaryBuffer[leftPointer], auxiliaryBuffer[rightPointer]) <= 0 {
			elements[currentDestination] = auxiliaryBuffer[leftPointer]
			leftPointer++
		} else {
			elements[currentDestination] = auxiliaryBuffer[rightPointer]
			rightPointer++
		}
		currentDestination++
	}

	for leftPointer <= midIndex {
		elements[currentDestination] = auxiliaryBuffer[leftPointer]
		leftPointer++
		currentDestination++
	}
}
