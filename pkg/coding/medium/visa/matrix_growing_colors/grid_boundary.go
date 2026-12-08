package main

// GridCoordinate [Grid Boundary & Neighbors] represents a 2D discrete cell position within the matrix.
type GridCoordinate struct {
	Row    int
	Column int
}

// GridBoundary [Grid Boundary & Neighbors] encapsulates matrix dimensions and provides coordinate boundary checks.
type GridBoundary struct {
	RowCount    int
	ColumnCount int
}

// NewGridBoundary initializes a boundary checker for a given row and column count.
func NewGridBoundary(rowCount int, columnCount int) GridBoundary {
	return GridBoundary{
		RowCount:    rowCount,
		ColumnCount: columnCount,
	}
}

// IsInside [Grid Boundary & Neighbors] verifies whether a given coordinate falls within valid matrix boundaries.
func (boundary GridBoundary) IsInside(coordinate GridCoordinate) bool {
	return coordinate.Row >= 0 && coordinate.Row < boundary.RowCount &&
		coordinate.Column >= 0 && coordinate.Column < boundary.ColumnCount
}

// FourDirectionalNeighbors [Grid Boundary & Neighbors] computes all adjacent orthogonal coordinates (North, South, East, West).
func (boundary GridBoundary) FourDirectionalNeighbors(coordinate GridCoordinate) []GridCoordinate {
	directionalOffsets := []GridCoordinate{
		{Row: -1, Column: 0}, // North
		{Row: 1, Column: 0},  // South
		{Row: 0, Column: -1}, // West
		{Row: 0, Column: 1},  // East
	}

	validNeighbors := make([]GridCoordinate, 0, len(directionalOffsets))
	for _, offset := range directionalOffsets {
		candidateNeighbor := GridCoordinate{
			Row:    coordinate.Row + offset.Row,
			Column: coordinate.Column + offset.Column,
		}
		if boundary.IsInside(candidateNeighbor) {
			validNeighbors = append(validNeighbors, candidateNeighbor)
		}
	}
	return validNeighbors
}
