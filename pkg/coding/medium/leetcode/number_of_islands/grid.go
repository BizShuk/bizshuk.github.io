package main

// Grid [Grid Bounds & Indexing] is a read-only, bounds-safe view of a rectangular 0/1 matrix.
type Grid struct {
	cells [][]int
	rows  int
	cols  int
}

// NewGrid wraps matrix without copying it; the column count comes from the first row.
func NewGrid(matrix [][]int) *Grid {
	grid := &Grid{cells: matrix, rows: len(matrix)}
	if grid.rows > 0 {
		grid.cols = len(matrix[0])
	}
	return grid
}

// Rows [Grid Bounds & Indexing] returns the number of rows.
func (grid *Grid) Rows() int { return grid.rows }

// Cols [Grid Bounds & Indexing] returns the number of columns.
func (grid *Grid) Cols() int { return grid.cols }

// IsLand [Grid Bounds & Indexing] reports whether (row, col) is inside the grid and holds a 1.
func (grid *Grid) IsLand(row, col int) bool {
	return row >= 0 && row < grid.rows && col >= 0 && col < grid.cols && grid.cells[row][col] == 1
}

// Index [Grid Bounds & Indexing] flattens (row, col) into a single row-major index in [0, Rows*Cols).
func (grid *Grid) Index(row, col int) int {
	return row*grid.cols + col
}
