package main

import "testing"

func TestCanCross(t *testing.T) {
	tests := []struct {
		name   string
		stones []int
		want   bool
	}{
		{
			name:   "leetcode example 1 reachable",
			stones: []int{0, 1, 3, 5, 6, 8, 12, 17},
			want:   true,
		},
		{
			name:   "leetcode example 2 unreachable",
			stones: []int{0, 1, 2, 3, 4, 8, 9, 11},
			want:   false,
		},
		{
			name:   "non-dominating jump sizes counterexample",
			stones: []int{0, 1, 2, 3, 4, 6, 7},
			want:   true,
		},
		{
			name:   "first jump cannot reach second stone",
			stones: []int{0, 2},
			want:   false,
		},
		{
			name:   "two stones reachable",
			stones: []int{0, 1},
			want:   true,
		},
		{
			name:   "single stone already at target",
			stones: []int{0},
			want:   true,
		},
		{
			name:   "requires smaller k to hit exact landing",
			stones: []int{0, 1, 3, 6, 10, 13, 15, 18},
			want:   true,
		},
	}

	for _, tc := range tests {
		t.Run(tc.name, func(t *testing.T) {
			if got := CanCross(tc.stones); got != tc.want {
				t.Fatalf("CanCross(%v) = %v, want %v", tc.stones, got, tc.want)
			}
		})
	}
}
