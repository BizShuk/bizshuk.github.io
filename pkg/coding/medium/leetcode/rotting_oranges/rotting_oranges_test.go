package main

import "testing"

func TestOrangesRotting(testRunner *testing.T) {
	testCases := []struct {
		name     string
		grid     [][]int
		expected int
	}{
		{
			name: "LeetCode Example 1: spreads in 4 minutes",
			grid: [][]int{
				{2, 1, 1},
				{1, 1, 0},
				{0, 1, 1},
			},
			expected: 4,
		},
		{
			name: "LeetCode Example 2: isolated fresh orange returns -1",
			grid: [][]int{
				{2, 1, 1},
				{0, 1, 1},
				{1, 0, 1},
			},
			expected: -1,
		},
		{
			name: "LeetCode Example 3: no fresh oranges at minute 0",
			grid: [][]int{
				{0, 2},
			},
			expected: 0,
		},
		{
			name: "Only fresh oranges and no rotten source",
			grid: [][]int{
				{1, 1},
			},
			expected: -1,
		},
		{
			name: "Multi-source simultaneous spread",
			grid: [][]int{
				{2, 1, 1, 1, 2},
			},
			expected: 2,
		},
	}

	for _, testCase := range testCases {
		testRunner.Run(testCase.name, func(subTest *testing.T) {
			actual := OrangesRotting(testCase.grid)
			if actual != testCase.expected {
				subTest.Fatalf("got %d, want %d", actual, testCase.expected)
			}
		})
	}
}
