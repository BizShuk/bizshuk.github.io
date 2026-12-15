package main

type gridCoord struct {
	row int
	col int
}

// OrangesRotting [Multi-Source BFS] returns the minimum minutes until no fresh orange remains, or -1 if impossible.
func OrangesRotting(grid [][]int) int {
	if len(grid) == 0 || len(grid[0]) == 0 {
		return 0
	}

	rowCount := len(grid)
	colCount := len(grid[0])

	// Clone grid to avoid mutating the caller's input matrix.
	stateGrid := make([][]int, rowCount)
	queue := make([]gridCoord, 0)
	freshCount := 0

	// [Initial Seed & Fresh Count]
	for row := 0; row < rowCount; row++ {
		stateGrid[row] = make([]int, colCount)
		copy(stateGrid[row], grid[row])
		for col := 0; col < colCount; col++ {
			switch stateGrid[row][col] {
			case 2:
				queue = append(queue, gridCoord{row: row, col: col})
			case 1:
				freshCount++
			}
		}
	}

	if freshCount == 0 {
		return 0
	}

	directions := [4]gridCoord{
		{row: -1, col: 0},
		{row: 1, col: 0},
		{row: 0, col: -1},
		{row: 0, col: 1},
	}

	minutes := 0
	// [Level-Order Wave Propagation]
	for len(queue) > 0 && freshCount > 0 {
		levelSize := len(queue)
		for idx := 0; idx < levelSize; idx++ {
			current := queue[idx]
			for _, delta := range directions {
				nextRow := current.row + delta.row
				nextCol := current.col + delta.col
				if nextRow < 0 || nextRow >= rowCount || nextCol < 0 || nextCol >= colCount {
					continue
				}
				if stateGrid[nextRow][nextCol] != 1 {
					continue
				}
				stateGrid[nextRow][nextCol] = 2
				freshCount--
				queue = append(queue, gridCoord{row: nextRow, col: nextCol})
			}
		}
		queue = queue[levelSize:]
		minutes++
	}

	if freshCount > 0 {
		return -1
	}
	return minutes
}
