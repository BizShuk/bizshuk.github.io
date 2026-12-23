package graph

// FindIslandCountUF counts the number of islands (connected 1s) in a 2D grid
// using a Union-Find (Disjoint Set) data structure without mutating the input.
func FindIslandCountUF(land [][]int) int {
	if len(land) == 0 || len(land[0]) == 0 {
		return 0
	}

	uf := NewUnionFind(land)
	rowLen, colLen := len(land), len(land[0])

	hashIdx := func(x, y int) int {
		return x*colLen + y
	}

	for row := 0; row < rowLen; row++ {
		for col := 0; col < colLen; col++ {
			val := land[row][col]
			if val == 0 {
				continue
			}
			hid := hashIdx(row, col)

			if col-1 >= 0 && land[row][col-1] == 1 {
				uf.Union(hid, hashIdx(row, col-1))
			}

			if row-1 >= 0 && land[row-1][col] == 1 {
				uf.Union(hid, hashIdx(row-1, col))
			}
		}
	}
	return uf.count
}

type UnionFind struct {
	rank  []int
	count int
}

func NewUnionFind(land [][]int) UnionFind {
	uf := UnionFind{}
	row, col := len(land), len(land[0])
	uf.rank = make([]int, row*col)
	hashIdx := func(x, y int) int {
		return x*col + y
	}
	for i := 0; i < row; i++ {
		for j := 0; j < col; j++ {
			if land[i][j] == 0 {
				continue
			}
			hid := hashIdx(i, j)
			uf.rank[hid] = hid
			uf.count++
		}
	}
	return uf
}

func (s UnionFind) Find(x int) int {
	if s.rank[x] != x {
		return s.Find(s.rank[x])
	}
	return x
}

func (s *UnionFind) Union(x, y int) bool {
	xParent := s.Find(x)
	yParent := s.Find(y)
	if xParent == yParent {
		return true
	}

	if xParent > yParent {
		xParent, yParent = yParent, xParent
	}

	s.rank[xParent] = yParent

	s.count--
	return true
}
