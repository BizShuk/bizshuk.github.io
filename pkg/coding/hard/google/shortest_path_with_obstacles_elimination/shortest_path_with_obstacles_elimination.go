package main

// ShortestPathSolver [3D Obstacle BFS] is the entry point composing ObstacleBFSSolver.
type ShortestPathSolver struct {
	bfsSolver *ObstacleBFSSolver
}

// NewShortestPathSolver creates a ShortestPathSolver.
func NewShortestPathSolver() *ShortestPathSolver {
	return &ShortestPathSolver{
		bfsSolver: NewObstacleBFSSolver(),
	}
}

// FindShortestPath [3D Obstacle BFS] returns the minimum number of steps to reach the bottom-right corner.
func (s *ShortestPathSolver) FindShortestPath(grid [][]int, maxEliminations int) int {
	return s.bfsSolver.Solve(grid, maxEliminations)
}
