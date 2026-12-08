package main

// LineCounters [O(1) Line Counting] tracks signed player contributions across rows, columns, and both diagonals.
type LineCounters struct {
	boardSize     int
	rowCounts     []int
	colCounts     []int
	diagCount     int
	antiDiagCount int
}

// NewLineCounters constructs a LineCounters for an boardSize x boardSize grid.
func NewLineCounters(boardSize int) *LineCounters {
	return &LineCounters{
		boardSize: boardSize,
		rowCounts: make([]int, boardSize),
		colCounts: make([]int, boardSize),
	}
}

// RecordMove [O(1) Line Counting] applies delta (+1 or -1) at (row, col) and reports whether that completes a line.
func (c *LineCounters) RecordMove(row int, col int, delta int) bool {
	// [Row, Column & Diagonal Update]
	c.rowCounts[row] += delta
	c.colCounts[col] += delta
	if row == col {
		c.diagCount += delta
	}
	if row+col == c.boardSize-1 {
		c.antiDiagCount += delta
	}

	// [Win Condition Check]
	target := c.boardSize * delta
	return c.rowCounts[row] == target ||
		c.colCounts[col] == target ||
		c.diagCount == target ||
		c.antiDiagCount == target
}
