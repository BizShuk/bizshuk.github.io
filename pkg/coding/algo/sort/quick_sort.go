package sort

import "cmp"

// QuickSorter 實作快速排序法（Quick Sort）。
//
// 演算法核心概念（High-Level Explanation）：
//  1. 基準劃分（Partitioning）：選定區間中點作為基準值（Pivot），使用雙指標向內掃描，
//     將小於 Pivot 的元素置於左側，大於 Pivot 的元素置於右側。
//  2. 原地遞迴（In-Place Divide & Conquer）：對分割後所形成的左右子區間分別遞迴執行排序，
//     無需額外配置陣列緩衝區。
//
// 時間複雜度：平均 O(N log N)，最差 O(N^2)；額外空間複雜度為遞迴呼叫堆疊 O(log N)。
type QuickSorter[T cmp.Ordered] struct{}

// NewQuickSort creates a new QuickSorter.
func NewQuickSort[T cmp.Ordered]() *QuickSorter[T] {
	return &QuickSorter[T]{}
}

// Sort returns a sorted copy of elements in non-decreasing order without modifying the original slice.
func (sorter *QuickSorter[T]) Sort(elements []T) []T {
	if len(elements) <= 1 {
		copiedElements := make([]T, len(elements))
		copy(copiedElements, elements)
		return copiedElements
	}

	resultElements := make([]T, len(elements))
	copy(resultElements, elements)
	sorter.SortInPlace(resultElements)
	return resultElements
}

// SortInPlace sorts elements in-place using quicksort.
func (sorter *QuickSorter[T]) SortInPlace(elements []T) {
	if len(elements) <= 1 {
		return
	}
	sorter.quickSortRecursive(elements, 0, len(elements)-1)
}

func (sorter *QuickSorter[T]) quickSortRecursive(elements []T, leftIndex, rightIndex int) {
	if leftIndex >= rightIndex {
		return
	}

	pivotIndex := sorter.partition(elements, leftIndex, rightIndex)
	sorter.quickSortRecursive(elements, leftIndex, pivotIndex-1)
	sorter.quickSortRecursive(elements, pivotIndex+1, rightIndex)
}

func (sorter *QuickSorter[T]) partition(elements []T, leftIndex, rightIndex int) int {
	// Median-of-three pivot selection to prevent worst-case performance on already-sorted slices
	middleIndex := leftIndex + (rightIndex-leftIndex)/2
	if cmp.Compare(elements[middleIndex], elements[leftIndex]) < 0 {
		elements[leftIndex], elements[middleIndex] = elements[middleIndex], elements[leftIndex]
	}
	if cmp.Compare(elements[rightIndex], elements[leftIndex]) < 0 {
		elements[leftIndex], elements[rightIndex] = elements[rightIndex], elements[leftIndex]
	}
	if cmp.Compare(elements[rightIndex], elements[middleIndex]) < 0 {
		elements[middleIndex], elements[rightIndex] = elements[rightIndex], elements[middleIndex]
	}

	// Move median pivot to rightIndex - 1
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
