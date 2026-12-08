package main

// StatePruner [Dominance State Pruning] tracks the maximum remaining obstacle eliminations seen at each cell
// so that dominated BFS states are pruned in O(1) time.
type StatePruner struct {
	bestRemaining [][]int
}

// NewStatePruner initializes a StatePruner for a rows x cols grid.
func NewStatePruner(rows, cols int) *StatePruner {
	bestRemaining := make([][]int, rows)
	for row := 0; row < rows; row++ {
		bestRemaining[row] = make([]int, cols)
		for col := 0; col < cols; col++ {
			bestRemaining[row][col] = -1
		}
	}
	return &StatePruner{bestRemaining: bestRemaining}
}

// ShouldVisit [Dominance State Pruning] returns true and updates the record if remainingEliminations strictly
// exceeds the best previously recorded value at (row, col).
func (p *StatePruner) ShouldVisit(row, col, remainingEliminations int) bool {
	if remainingEliminations <= p.bestRemaining[row][col] {
		return false
	}
	p.bestRemaining[row][col] = remainingEliminations
	return true
}
