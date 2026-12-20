package main

import "testing"

func TestNumSubarrayProductLessThanK(testRunner *testing.T) {
	testCases := []struct {
		name     string
		nums     []int
		k        int
		expected int
	}{
		{
			name:     "LeetCode Example 1: strictly less than 100",
			nums:     []int{10, 5, 2, 6},
			k:        100,
			expected: 8,
		},
		{
			name:     "LeetCode Example 2: k is 0",
			nums:     []int{1, 2, 3},
			k:        0,
			expected: 0,
		},
		{
			name:     "Edge case: k is 1 returns 0 for positive nums",
			nums:     []int{1, 1, 1},
			k:        1,
			expected: 0,
		},
		{
			name:     "All ones with k=2 counts all n*(n+1)/2 subarrays",
			nums:     []int{1, 1, 1},
			k:        2,
			expected: 6,
		},
		{
			name:     "Single element larger than k",
			nums:     []int{10, 2, 3},
			k:        6,
			expected: 2,
		},
		{
			name:     "Strict inequality excludes product equal to k",
			nums:     []int{2, 5},
			k:        10,
			expected: 2,
		},
	}

	for _, testCase := range testCases {
		testRunner.Run(testCase.name, func(subTest *testing.T) {
			actual := NumSubarrayProductLessThanK(testCase.nums, testCase.k)
			if actual != testCase.expected {
				subTest.Fatalf("NumSubarrayProductLessThanK(%v, %d) = %d, want %d", testCase.nums, testCase.k, actual, testCase.expected)
			}
		})
	}
}
