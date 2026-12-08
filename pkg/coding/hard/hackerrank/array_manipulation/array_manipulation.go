package main

// ArrayManipulation [Difference Array & Prefix Sum] computes the maximum value in an array of size arrayLength (1-indexed)
// initially filled with zeros, after applying all range additions [startIndex, endIndex, addValue].
func ArrayManipulation(arrayLength int, queries [][]int) int64 {
	// [Difference Array Allocation] diff array of size arrayLength+2 to safely handle 1-indexed operations and endIndex+1 bounds
	diff := make([]int64, arrayLength+2)

	// [Range Difference Marking]
	for _, query := range queries {
		startIndex, endIndex, addValue := query[0], query[1], int64(query[2])
		diff[startIndex] += addValue
		diff[endIndex+1] -= addValue
	}

	var maxVal int64 = 0
	var currVal int64 = 0

	// [Prefix Sum Maximum Scan]
	for index := 1; index <= arrayLength; index++ {
		currVal += diff[index]
		// 若前綴累加和（還原後的陣列元素值）大於當前最大值，則更新最大值
		if currVal > maxVal {
			maxVal = currVal
		}
	}

	return maxVal
}
