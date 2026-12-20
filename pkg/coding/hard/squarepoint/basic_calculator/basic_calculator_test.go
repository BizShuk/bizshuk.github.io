package main

import "testing"

func TestCalculate(testRunner *testing.T) {
	testCases := []struct {
		name     string
		expr     string
		expected int
	}{
		{
			name:     "LeetCode Example 1: simple addition",
			expr:     "1 + 1",
			expected: 2,
		},
		{
			name:     "LeetCode Example 2: spaces and subtraction",
			expr:     " 2-1 + 2 ",
			expected: 3,
		},
		{
			name:     "LeetCode Example 3: nested parentheses",
			expr:     "(1+(4+5+2)-3)+(6+8)",
			expected: 23,
		},
		{
			name:     "Unary minus before number",
			expr:     "-42 + 12",
			expected: -30,
		},
		{
			name:     "Unary minus before nested parentheses",
			expr:     "-(3 + (4 + 5))",
			expected: -12,
		},
		{
			name:     "Unary minus inside parentheses",
			expr:     "1 - (-2)",
			expected: 3,
		},
		{
			name:     "Multi-digit integers and deep nesting",
			expr:     "((100 - (20 + 30)) - 15)",
			expected: 35,
		},
		{
			name:     "Subtraction before parentheses",
			expr:     "2 - (3 + 4)",
			expected: -5,
		},
	}

	for _, testCase := range testCases {
		testRunner.Run(testCase.name, func(subTest *testing.T) {
			actual := Calculate(testCase.expr)
			if actual != testCase.expected {
				subTest.Fatalf("Calculate(%q) = %d, want %d", testCase.expr, actual, testCase.expected)
			}
		})
	}
}
