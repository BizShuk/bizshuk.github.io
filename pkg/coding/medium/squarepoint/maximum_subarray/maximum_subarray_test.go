package main

import "testing"

func TestMaxSubArray(t *testing.T) {
	tests := []struct {
		name      string
		nums      []int
		wantSum   int
		wantLeft  int
		wantRight int
	}{
		{
			name:      "example 1 mixed",
			nums:      []int{-2, 1, -3, 4, -1, 2, 1, -5, 4},
			wantSum:   6,
			wantLeft:  3,
			wantRight: 6,
		},
		{
			name:      "example 2 single element",
			nums:      []int{1},
			wantSum:   1,
			wantLeft:  0,
			wantRight: 0,
		},
		{
			name:      "example 3 mostly positive",
			nums:      []int{5, 4, -1, 7, 8},
			wantSum:   23,
			wantLeft:  0,
			wantRight: 4,
		},
		{
			name:      "all negative",
			nums:      []int{-5, -2, -8, -3},
			wantSum:   -2,
			wantLeft:  1,
			wantRight: 1,
		},
		{
			name:      "single negative",
			nums:      []int{-7},
			wantSum:   -7,
			wantLeft:  0,
			wantRight: 0,
		},
		{
			name:      "reset after best does not clobber bounds",
			nums:      []int{10, -20, 3},
			wantSum:   10,
			wantLeft:  0,
			wantRight: 0,
		},
	}

	for _, tc := range tests {
		t.Run(tc.name, func(t *testing.T) {
			if got := MaxSubArray(tc.nums); got != tc.wantSum {
				t.Fatalf("MaxSubArray(%v) = %d, want %d", tc.nums, got, tc.wantSum)
			}
			gotSum, gotL, gotR := MaxSubArrayWithBounds(tc.nums)
			if gotSum != tc.wantSum || gotL != tc.wantLeft || gotR != tc.wantRight {
				t.Fatalf("MaxSubArrayWithBounds(%v) = (%d, %d, %d), want (%d, %d, %d)",
					tc.nums, gotSum, gotL, gotR, tc.wantSum, tc.wantLeft, tc.wantRight)
			}
		})
	}
}
