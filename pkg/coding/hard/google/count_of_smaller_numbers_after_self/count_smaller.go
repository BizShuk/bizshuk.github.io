package main

type indexedValue struct {
	val     int
	origIdx int
}

// CountSmaller returns for each index the count of strictly smaller elements to its right.
func CountSmaller(nums []int) []int {
	length := len(nums)
	counts := make([]int, length)
	items := make([]indexedValue, length)
	scratch := make([]indexedValue, length)
	for idx, val := range nums {
		items[idx] = indexedValue{val: val, origIdx: idx}
	}

	var mergeSort func(left, right int)
	mergeSort = func(left, right int) {
		if left >= right {
			return
		}
		mid := left + (right-left)/2
		mergeSort(left, mid)
		mergeSort(mid+1, right)

		leftPtr, rightPtr := left, mid+1
		writePtr := left
		rightPlaced := 0

		for leftPtr <= mid && rightPtr <= right {
			if items[rightPtr].val < items[leftPtr].val {
				rightPlaced++
				scratch[writePtr] = items[rightPtr]
				rightPtr++
			} else {
				counts[items[leftPtr].origIdx] += rightPlaced
				scratch[writePtr] = items[leftPtr]
				leftPtr++
			}
			writePtr++
		}
		for leftPtr <= mid {
			counts[items[leftPtr].origIdx] += rightPlaced
			scratch[writePtr] = items[leftPtr]
			leftPtr++
			writePtr++
		}
		for rightPtr <= right {
			scratch[writePtr] = items[rightPtr]
			rightPtr++
			writePtr++
		}
		copy(items[left:right+1], scratch[left:right+1])
	}

	if length > 0 {
		mergeSort(0, length-1)
	}
	return counts
}
