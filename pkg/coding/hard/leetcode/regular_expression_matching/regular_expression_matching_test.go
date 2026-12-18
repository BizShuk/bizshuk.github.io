package main

import "testing"

func TestIsMatch(testRunner *testing.T) {
	testCases := []struct {
		name     string
		text     string
		pattern  string
		expected bool
	}{
		{
			name:     "LeetCode Example 1: partial match is false",
			text:     "aa",
			pattern:  "a",
			expected: false,
		},
		{
			name:     "LeetCode Example 2: Kleene star repeats preceding char",
			text:     "aa",
			pattern:  "a*",
			expected: true,
		},
		{
			name:     "LeetCode Example 3: dot-star matches any string",
			text:     "ab",
			pattern:  ".*",
			expected: true,
		},
		{
			name:     "Zero-occurrence skip with leading star pair",
			text:     "aab",
			pattern:  "c*a*b",
			expected: true,
		},
		{
			name:     "Dot-star cannot satisfy unmatched trailing literal",
			text:     "ab",
			pattern:  ".*c",
			expected: false,
		},
		{
			name:     "Empty text matches repeating star pairs",
			text:     "",
			pattern:  "a*b*",
			expected: true,
		},
		{
			name:     "Empty text does not match literal pattern",
			text:     "",
			pattern:  "a",
			expected: false,
		},
		{
			name:     "Classic mississippi mismatch",
			text:     "mississippi",
			pattern:  "mis*is*p*.",
			expected: false,
		},
		{
			name:     "Classic mississippi full match",
			text:     "mississippi",
			pattern:  "mis*is*ip*.",
			expected: true,
		},
	}

	for _, testCase := range testCases {
		testRunner.Run(testCase.name, func(subTest *testing.T) {
			actual := IsMatch(testCase.text, testCase.pattern)
			if actual != testCase.expected {
				subTest.Fatalf("IsMatch(%q, %q) = %v, want %v", testCase.text, testCase.pattern, actual, testCase.expected)
			}
		})
	}
}
