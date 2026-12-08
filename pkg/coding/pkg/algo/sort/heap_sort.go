package sort

import "cmp"

// HeapSorter 實作原地堆積排序法（In-Place Heap Sort）。
//
// 演算法核心概念（High-Level Explanation）：
//  1. 建立最大堆積（Build Max-Heap）：由最後一個非葉子節點向陣列起點反向執行下沉（Sift-Down），
//     將無序陣列在 O(N) 時間內轉換為最大堆積結構（父節點恆大於等於子節點）。
//  2. 依序取出最大值（Sort Phase）：反覆將堆頂最大元素與當前未排序區間的末端元素交換，
//     縮減有效堆積範圍，並對新的堆頂重新執行下沉修復。
//
// 時間複雜度：最佳/最差/平均皆為 O(N log N)，額外空間複雜度為 O(1)（嚴格原地操作）。
type HeapSorter[T cmp.Ordered] struct{}

// NewHeapSort creates an instance of HeapSorter.
func NewHeapSort[T cmp.Ordered]() *HeapSorter[T] {
	return &HeapSorter[T]{}
}

// Sort returns a sorted copy of elements in non-decreasing order.
func (sorter *HeapSorter[T]) Sort(elements []T) []T {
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

// SortInPlace sorts elements in-place with O(1) auxiliary space using heap sort.
func (sorter *HeapSorter[T]) SortInPlace(elements []T) {
	totalElements := len(elements)
	if totalElements <= 1 {
		return
	}

	// Build max-heap starting from the last internal node
	for rootIndex := totalElements/2 - 1; rootIndex >= 0; rootIndex-- {
		sorter.siftDown(elements, rootIndex, totalElements)
	}

	// Extract elements one by one from heap
	for endBoundary := totalElements - 1; endBoundary > 0; endBoundary-- {
		elements[0], elements[endBoundary] = elements[endBoundary], elements[0]
		sorter.siftDown(elements, 0, endBoundary)
	}
}

func (sorter *HeapSorter[T]) siftDown(elements []T, rootIndex, heapSize int) {
	currentRoot := rootIndex

	for {
		leftChildIndex := 2*currentRoot + 1
		rightChildIndex := 2*currentRoot + 2
		largestIndex := currentRoot

		if leftChildIndex < heapSize && cmp.Compare(elements[leftChildIndex], elements[largestIndex]) > 0 {
			largestIndex = leftChildIndex
		}
		if rightChildIndex < heapSize && cmp.Compare(elements[rightChildIndex], elements[largestIndex]) > 0 {
			largestIndex = rightChildIndex
		}

		if largestIndex == currentRoot {
			break
		}

		elements[currentRoot], elements[largestIndex] = elements[largestIndex], elements[currentRoot]
		currentRoot = largestIndex
	}
}
