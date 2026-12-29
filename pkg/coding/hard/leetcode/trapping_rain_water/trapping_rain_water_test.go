package main

import "testing"

func TestTrappingRainWater(t *testing.T) {
	tests := []struct {
		name    string
		heights []int
		want    int
	}{
		{name: "leetcode example 1", heights: []int{0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1}, want: 6},
		{name: "leetcode example 2", heights: []int{4, 2, 0, 3, 2, 5}, want: 9},
		{name: "empty", heights: []int{}, want: 0},
		{name: "single bar", heights: []int{5}, want: 0},
		{name: "two bars", heights: []int{5, 1}, want: 0},
		{name: "flat", heights: []int{3, 3, 3, 3}, want: 0},
		{name: "strictly increasing", heights: []int{1, 2, 3, 4, 5}, want: 0},
		{name: "strictly decreasing", heights: []int{5, 4, 3, 2, 1}, want: 0},
		{name: "single valley", heights: []int{3, 0, 3}, want: 3},
	}

	for _, tc := range tests {
		t.Run(tc.name, func(t *testing.T) {
			gotTwoPtr := NewTwoPointerScanner(tc.heights).Total()
			if gotTwoPtr != tc.want {
				t.Fatalf("TwoPointerScanner.Total() = %d, want %d", gotTwoPtr, tc.want)
			}
			gotPrefixSuffix := NewPrefixSuffixMax(tc.heights).Total()
			if gotPrefixSuffix != tc.want {
				t.Fatalf("PrefixSuffixMax.Total() = %d, want %d", gotPrefixSuffix, tc.want)
			}
		})
	}
}
