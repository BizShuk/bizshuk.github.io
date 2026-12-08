package main

// ColorExpander [Simultaneous Color Expansion] coordinates simultaneous multi-source BFS propagation across the matrix.
type ColorExpander struct {
	boundary GridBoundary
}

// NewColorExpander constructs an expander for matrices adhering to the specified boundary.
func NewColorExpander(boundary GridBoundary) *ColorExpander {
	return &ColorExpander{
		boundary: boundary,
	}
}

// CloneGrid [Grid State Snapshot] creates an independent deep copy of the provided 2D integer slice.
func CloneGrid(sourceGrid [][]int) [][]int {
	if len(sourceGrid) == 0 {
		return [][]int{}
	}
	clonedGrid := make([][]int, len(sourceGrid))
	for rowIndex := 0; rowIndex < len(sourceGrid); rowIndex++ {
		clonedGrid[rowIndex] = make([]int, len(sourceGrid[rowIndex]))
		copy(clonedGrid[rowIndex], sourceGrid[rowIndex])
	}
	return clonedGrid
}

// StepExpansion [Simultaneous Color Expansion] executes a single discrete unit time step of outward propagation.
// It returns the newly evolved grid and a boolean indicating whether any changes occurred.
func (expander *ColorExpander) StepExpansion(currentGrid [][]int) ([][]int, bool) {
	if len(currentGrid) == 0 || len(currentGrid[0]) == 0 {
		return currentGrid, false
	}

	rowCount := len(currentGrid)
	columnCount := len(currentGrid[0])
	nextGrid := CloneGrid(currentGrid)

	// [Candidate Claim Collection] Map empty target cell -> set of unique claiming colors
	expansionClaims := make(map[GridCoordinate]map[int]struct{})

	for rowIndex := 0; rowIndex < rowCount; rowIndex++ {
		for columnIndex := 0; columnIndex < columnCount; columnIndex++ {
			activeColor := currentGrid[rowIndex][columnIndex]
			if activeColor == 0 {
				continue
			}

			originCoordinate := GridCoordinate{Row: rowIndex, Column: columnIndex}
			neighbors := expander.boundary.FourDirectionalNeighbors(originCoordinate)

			for _, neighbor := range neighbors {
				// Only unoccupied cells can be claimed
				if currentGrid[neighbor.Row][neighbor.Column] == 0 {
					if _, exists := expansionClaims[neighbor]; !exists {
						expansionClaims[neighbor] = make(map[int]struct{})
					}
					expansionClaims[neighbor][activeColor] = struct{}{}
				}
			}
		}
	}

	// [Collision Resolution & Commit]
	stateModified := false
	for targetCoord, claimingColors := range expansionClaims {
		if len(claimingColors) == 1 {
			// Unanimous claim by a single color
			for winningColor := range claimingColors {
				nextGrid[targetCoord.Row][targetCoord.Column] = winningColor
				stateModified = true
			}
		}
		// If len(claimingColors) > 1, collision occurs; the cell remains 0 (popped/neutralized).
	}

	return nextGrid, stateModified
}
