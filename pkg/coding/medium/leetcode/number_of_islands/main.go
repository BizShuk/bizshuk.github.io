package main

import (
	ds "coding/pkg/data_structure/union_find"
	"fmt"
)

func main() {
	Example_integration()
}

// Example_integration performs the row-major sweep by hand on a small grid:
// Grid answers "is this land and what is its index", UnionFind merges each land
// cell with the neighbour above and to its left, and Sets counts the islands.
func Example_integration() {
	grid := NewGrid([][]int{{1, 1}, {0, 1}})
	unionFind := ds.NewUnionFind(grid.Rows() * grid.Cols())
	for row := range grid.Rows() {
		for col := range grid.Cols() {
			if !grid.IsLand(row, col) {
				continue
			}
			unionFind.Add(grid.Index(row, col))
			if col > 0 && grid.IsLand(row, col-1) {
				unionFind.Union(grid.Index(row, col), grid.Index(row, col-1))
			}
			if row > 0 && grid.IsLand(row-1, col) {
				unionFind.Union(grid.Index(row, col), grid.Index(row-1, col))
			}
		}
	}
	fmt.Println("union-find sets:", unionFind.Sets())
	// Output:
	// union-find sets: 1
}
