package main

// NumIslands counts connected components of '1's in a 2D grid.
func NumIslands(grid [][]byte) int {
	if len(grid) == 0 || len(grid[0]) == 0 {
		return 0
	}

	rows, cols := len(grid), len(grid[0])
	islandCount := 0

	var floodFill func(row, col int)
	floodFill = func(row, col int) {
		if row < 0 || row >= rows || col < 0 || col >= cols || grid[row][col] != '1' {
			return
		}
		grid[row][col] = '0'
		floodFill(row+1, col)
		floodFill(row-1, col)
		floodFill(row, col+1)
		floodFill(row, col-1)
	}

	for row := 0; row < rows; row++ {
		for col := 0; col < cols; col++ {
			if grid[row][col] == '1' {
				islandCount++
				floodFill(row, col)
			}
		}
	}
	return islandCount
}
