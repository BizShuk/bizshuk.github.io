package main

// ObstacleBFSSolver [3D Obstacle BFS] finds the shortest grid path with up to K obstacle eliminations.
type ObstacleBFSSolver struct{}

// NewObstacleBFSSolver creates an ObstacleBFSSolver.
func NewObstacleBFSSolver() *ObstacleBFSSolver {
	return &ObstacleBFSSolver{}
}

// Solve [3D Obstacle BFS] computes the minimum steps from (0,0) to (rows-1, cols-1), or -1 if unreachable.
func (s *ObstacleBFSSolver) Solve(grid [][]int, maxEliminations int) int {
	if len(grid) == 0 || len(grid[0]) == 0 {
		return -1
	}

	rows := len(grid)
	cols := len(grid[0])
	if rows == 1 && cols == 1 {
		return 0
	}

	// [Manhattan Distance Fast Path]
	manhattanDistance := rows + cols - 2
	if maxEliminations >= manhattanDistance {
		return manhattanDistance
	}

	// [Grid Transition]
	navigator := NewGridNavigator(rows, cols)
	// [Dominance State Pruning]
	pruner := NewStatePruner(rows, cols)

	initialState := GridState{
		Row:                   0,
		Col:                   0,
		RemainingEliminations: maxEliminations,
		Steps:                 0,
	}
	pruner.ShouldVisit(0, 0, maxEliminations)

	queue := []GridState{initialState}
	targetRow, targetCol := rows-1, cols-1

	// [Level-Order BFS Expansion]
	for queueHead := 0; queueHead < len(queue); queueHead++ {
		currentState := queue[queueHead]
		// [Grid Transition]
		for _, nextState := range navigator.NextStates(grid, currentState) {
			if nextState.Row == targetRow && nextState.Col == targetCol {
				return nextState.Steps
			}
			// [Dominance State Pruning]
			if pruner.ShouldVisit(nextState.Row, nextState.Col, nextState.RemainingEliminations) {
				queue = append(queue, nextState)
			}
		}
	}

	return -1
}
