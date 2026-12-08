package main

import (
	"strconv"
	"strings"
)

// GetPermutation returns the kthOrder-th (1-indexed) permutation of 1..totalDigits.
func GetPermutation(totalDigits, kthOrder int) string {
	factorial := make([]int, totalDigits+1)
	factorial[0] = 1
	candidates := make([]int, totalDigits)
	for idx := 1; idx <= totalDigits; idx++ {
		factorial[idx] = factorial[idx-1] * idx
		candidates[idx-1] = idx
	}

	remaining := kthOrder - 1
	var builder strings.Builder
	for pos := totalDigits; pos >= 1; pos-- {
		blockSize := factorial[pos-1]
		pickIdx := remaining / blockSize
		builder.WriteString(strconv.Itoa(candidates[pickIdx]))
		candidates = append(candidates[:pickIdx], candidates[pickIdx+1:]...)
		remaining %= blockSize
	}
	return builder.String()
}
