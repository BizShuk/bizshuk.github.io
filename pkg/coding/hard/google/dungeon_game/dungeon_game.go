package main

import "math"

// CalculateMinimumHP returns the minimum initial health needed to rescue the princess.
func CalculateMinimumHP(dungeon [][]int) int {
	rows, cols := len(dungeon), len(dungeon[0])
	minHealth := make([]int, cols+1)
	for idx := range minHealth {
		minHealth[idx] = math.MaxInt32
	}
	minHealth[cols-1] = 1

	for row := rows - 1; row >= 0; row-- {
		for col := cols - 1; col >= 0; col-- {
			nextMin := minHealth[col]
			if minHealth[col+1] < nextMin {
				nextMin = minHealth[col+1]
			}
			required := nextMin - dungeon[row][col]
			if required < 1 {
				required = 1
			}
			minHealth[col] = required
		}
	}
	return minHealth[0]
}
