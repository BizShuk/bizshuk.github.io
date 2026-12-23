package graph

// FindIslandCount counts the number of islands (connected 1s) in a 2D grid.
func FindIslandCount(land [][]int) int {
	if len(land) == 0 {
		return 0
	}

	rowLen, colLen, count := len(land), len(land[0]), 0
	var flip func(x, y int)
	flip = func(x, y int) {
		if x < 0 || x >= rowLen {
			return
		}
		if y < 0 || y >= colLen {
			return
		}
		val := land[x][y]
		if val != 1 {
			return
		}
		land[x][y] = 0
		flip(x+1, y)
		flip(x, y+1)
		flip(x-1, y)
		flip(x, y-1)
	}

	for row := 0; row < len(land); row++ {
		for col := 0; col < len(land[row]); col++ {
			val := land[row][col]
			if val == 0 {
				continue
			}
			count++
			flip(row, col)
		}
	}
	return count
}
