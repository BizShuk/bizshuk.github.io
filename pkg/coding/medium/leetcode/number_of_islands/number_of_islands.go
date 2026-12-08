package main

import ds "coding/pkg/data_structure/union_find"

// GetNumberOfIslands [Union-Find Island Sweep] counts 4-directionally connected groups of 1s in binaryMatrix.
// Each land cell joins its up and left land neighbours, so every edge is visited once.
func GetNumberOfIslands(binaryMatrix [][]int) int {
	// [Grid Bounds & Indexing]
	grid := NewGrid(binaryMatrix)
	islands := ds.NewUnionFind(grid.Rows() * grid.Cols())
	// [Row-Major Up-Left Union]
	for row := 0; row < grid.Rows(); row++ {
		for col := 0; col < grid.Cols(); col++ {
			if !grid.IsLand(row, col) {
				continue
			}
			cellIndex := grid.Index(row, col)
			islands.Add(cellIndex)
			if grid.IsLand(row-1, col) {
				islands.Union(cellIndex, grid.Index(row-1, col))
			}
			if grid.IsLand(row, col-1) {
				islands.Union(cellIndex, grid.Index(row, col-1))
			}
		}
	}
	return islands.Sets()
}
