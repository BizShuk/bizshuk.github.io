package main

import "testing"

func TestPerfectPairs(t *testing.T) {
	tests := []struct {
		name string
		nums []int
		want int64
	}{
		{
			name: "example 1 with zero",
			nums: []int{0, 1, 2, 3},
			want: 2,
		},
		{
			name: "example 2 with negatives",
			nums: []int{-3, 2, -1, 4},
			want: 4,
		},
		{
			name: "example 3 no valid pairs",
			nums: []int{1, 10, 100, 1000},
			want: 0,
		},
		{
			name: "all zeros",
			nums: []int{0, 0, 0},
			want: 3,
		},
		{
			name: "exact 2x boundary",
			nums: []int{-2, 4, -4, 2},
			want: 6, // abs=[2,2,4,4]: every pair satisfies max <= 2*min
		},
		{
			name: "just over 2x boundary",
			nums: []int{2, 5},
			want: 0,
		},
		{
			name: "large magnitude near 1e9",
			nums: []int{-1_000_000_000, 500_000_000, 1_000_000_000},
			want: 3,
		},
	}

	for _, tc := range tests {
		t.Run(tc.name, func(t *testing.T) {
			got := PerfectPairs(tc.nums)
			if got != tc.want {
				t.Fatalf("PerfectPairs(%v) = %d, want %d", tc.nums, got, tc.want)
			}
		})
	}
}
