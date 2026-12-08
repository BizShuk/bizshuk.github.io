package main

// GridState [3D Search State] represents a 3D BFS search state in the grid.
type GridState struct {
	Row                   int
	Col                   int
	RemainingEliminations int
	Steps                 int
}

// GridNavigator [Grid Transition] encapsulates 4-directional movement and boundary checks on a grid.
type GridNavigator struct {
	rows int
	cols int
}

// NewGridNavigator creates a GridNavigator for a rows x cols grid.
func NewGridNavigator(rows, cols int) *GridNavigator {
	return &GridNavigator{
		rows: rows,
		cols: cols,
	}
}

var cardinalDirections = [4][2]int{
	{1, 0},
	{-1, 0},
	{0, 1},
	{0, -1},
}

// NextStates [Grid Transition] returns valid adjacent states from currentState given grid obstacles.
func (nav *GridNavigator) NextStates(grid [][]int, currentState GridState) []GridState {
	next := make([]GridState, 0, 4)
	for _, dir := range cardinalDirections {
		nextRow := currentState.Row + dir[0]
		nextCol := currentState.Col + dir[1]

		// [Grid Boundary Check]
		if nextRow < 0 || nextRow >= nav.rows || nextCol < 0 || nextCol >= nav.cols {
			continue
		}

		// [Obstacle Elimination Budget Check]
		nextRemaining := currentState.RemainingEliminations - grid[nextRow][nextCol]
		if nextRemaining < 0 {
			continue
		}

		next = append(next, GridState{
			Row:                   nextRow,
			Col:                   nextCol,
			RemainingEliminations: nextRemaining,
			Steps:                 currentState.Steps + 1,
		})
	}
	return next
}
