package main

import "testing"

func TestLengthOfLIS(t *testing.T) {
	tests := []struct {
		name string
		nums []int
		want int
	}{
		{
			name: "example 1",
			nums: []int{10, 9, 2, 5, 3, 7, 101, 18},
			want: 4,
		},
		{
			name: "example 2",
			nums: []int{0, 1, 0, 3, 2, 3},
			want: 4,
		},
		{
			name: "example 3 all equal",
			nums: []int{7, 7, 7, 7, 7, 7, 7},
			want: 1,
		},
		{
			name: "monotonic stack counterexample",
			nums: []int{2, 3, 4, 1, 5},
			want: 4,
		},
		{
			name: "single element",
			nums: []int{42},
			want: 1,
		},
		{
			name: "strictly decreasing",
			nums: []int{9, 7, 5, 3, 1},
			want: 1,
		},
	}

	for _, tc := range tests {
		t.Run(tc.name, func(t *testing.T) {
			if got := LengthOfLIS(tc.nums); got != tc.want {
				t.Fatalf("LengthOfLIS(%v) = %d, want %d", tc.nums, got, tc.want)
			}
			if got := LengthOfLISDP(tc.nums); got != tc.want {
				t.Fatalf("LengthOfLISDP(%v) = %d, want %d", tc.nums, got, tc.want)
			}
		})
	}
}
