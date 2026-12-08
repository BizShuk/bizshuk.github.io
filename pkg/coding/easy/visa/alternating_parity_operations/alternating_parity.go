package main

import "math"

// CalculateMinParityOperations [Alternating Template Evaluation] calculates the minimum number of division-by-2 operations
// required to make the array have alternating parities.
// If it is impossible to satisfy either alternating pattern, it returns -1.
func CalculateMinParityOperations(arr []int) int {
	if len(arr) <= 1 {
		return 0
	}

	// [Even-First vs Odd-First Templates]
	cost0 := evaluatePattern(arr, 0) // pattern: [0, 1, 0, 1, ...]
	cost1 := evaluatePattern(arr, 1) // pattern: [1, 0, 1, 0, ...]

	// [Minimum Valid Cost Selection]
	if cost0 == -1 && cost1 == -1 {
		return -1
	}
	if cost0 == -1 {
		return cost1
	}
	if cost1 == -1 {
		return cost0
	}
	if cost0 < cost1 {
		return cost0
	}
	return cost1
}

// evaluatePattern [Alternating Template Evaluation] evaluates the total divisions needed to match pattern where index 0 has startParity.
func evaluatePattern(arr []int, startParity int) int {
	totalOps := 0
	for index, value := range arr {
		targetParity := (startParity + index) % 2
		// [Parity Division Count]
		ops, possible := CountDivisionsToParity(value, targetParity)
		if !possible {
			return -1
		}
		if math.MaxInt-totalOps < ops {
			return -1
		}
		totalOps += ops
	}
	return totalOps
}
