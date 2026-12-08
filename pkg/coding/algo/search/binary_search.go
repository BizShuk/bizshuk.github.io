package search

import "cmp"

// BinarySearcher 實作已排序序列的二分搜尋演算法（Binary Search）。
//
// 演算法核心概念（High-Level Explanation）：
//  1. 折半查找：針對單調遞增（Non-Decreasing）的有序序列，每次取搜尋範圍之中點比較。
//  2. 區間收斂：若中點值小於目標值，將左邊界移至中點右側；反之將右邊界移至中點左側，
//     每一步將搜尋區間縮小一半。
//  3. 邊界支援：提供精確搜尋（Search）、下界搜尋（LowerBound：首個 >= 目標值的位置）
//     與上界搜尋（UpperBound：首個 > 目標值的位置）。
//
// 時間複雜度：單次查詢 O(log N)，額外空間複雜度 O(1)。
type BinarySearcher[T cmp.Ordered] struct {
	elements []T
}

// NewBinarySearcher constructs a BinarySearcher with a copy of sortedElements.
// Note: sortedElements must already be in non-decreasing sorted order.
func NewBinarySearcher[T cmp.Ordered](sortedElements []T) *BinarySearcher[T] {
	copiedElements := make([]T, len(sortedElements))
	copy(copiedElements, sortedElements)
	return &BinarySearcher[T]{
		elements: copiedElements,
	}
}

// Elements returns a copy of the underlying sorted elements.
func (searcher *BinarySearcher[T]) Elements() []T {
	copiedElements := make([]T, len(searcher.elements))
	copy(copiedElements, searcher.elements)
	return copiedElements
}

// Search searches for targetElement and returns its index.
// If the element is not found, returns -1.
// If multiple duplicate elements exist, returns an arbitrary matching index.
func (searcher *BinarySearcher[T]) Search(targetElement T) int {
	lowIndex := 0
	highIndex := len(searcher.elements) - 1

	for lowIndex <= highIndex {
		midIndex := lowIndex + (highIndex-lowIndex)/2
		comparison := cmp.Compare(searcher.elements[midIndex], targetElement)

		if comparison == 0 {
			return midIndex
		} else if comparison < 0 {
			lowIndex = midIndex + 1
		} else {
			highIndex = midIndex - 1
		}
	}

	return -1
}

// Contains reports whether targetElement exists within the elements.
func (searcher *BinarySearcher[T]) Contains(targetElement T) bool {
	return searcher.Search(targetElement) != -1
}

// LowerBound returns the first index where elements[index] >= targetElement.
// If all elements are smaller than targetElement, it returns len(elements).
func (searcher *BinarySearcher[T]) LowerBound(targetElement T) int {
	lowIndex := 0
	highIndex := len(searcher.elements)

	for lowIndex < highIndex {
		midIndex := lowIndex + (highIndex-lowIndex)/2
		if cmp.Compare(searcher.elements[midIndex], targetElement) < 0 {
			lowIndex = midIndex + 1
		} else {
			highIndex = midIndex
		}
	}

	return lowIndex
}

// UpperBound returns the first index where elements[index] > targetElement.
// If no element is greater than targetElement, it returns len(elements).
func (searcher *BinarySearcher[T]) UpperBound(targetElement T) int {
	lowIndex := 0
	highIndex := len(searcher.elements)

	for lowIndex < highIndex {
		midIndex := lowIndex + (highIndex-lowIndex)/2
		if cmp.Compare(searcher.elements[midIndex], targetElement) <= 0 {
			lowIndex = midIndex + 1
		} else {
			highIndex = midIndex
		}
	}

	return lowIndex
}

// Count returns the frequency of targetElement in the sorted elements.
func (searcher *BinarySearcher[T]) Count(targetElement T) int {
	return searcher.UpperBound(targetElement) - searcher.LowerBound(targetElement)
}
