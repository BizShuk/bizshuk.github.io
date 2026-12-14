package main

import (
	"math"
	"testing"
)

func TestMinStack(testRunner *testing.T) {
	testCases := []struct {
		name     string
		actions  func(stack *MinStack) []int
		expected []int
	}{
		{
			name: "LeetCode example",
			actions: func(stack *MinStack) []int {
				stack.Push(-2)
				stack.Push(0)
				stack.Push(-3)
				firstMin := stack.GetMin()
				stack.Pop()
				topAfterPop := stack.Top()
				secondMin := stack.GetMin()
				return []int{firstMin, topAfterPop, secondMin}
			},
			expected: []int{-3, 0, -2},
		},
		{
			name: "Duplicate minimums",
			actions: func(stack *MinStack) []int {
				stack.Push(0)
				stack.Push(1)
				stack.Push(0)
				firstMin := stack.GetMin()
				stack.Pop()
				secondMin := stack.GetMin()
				return []int{firstMin, secondMin}
			},
			expected: []int{0, 0},
		},
		{
			name: "Int32 bounds without overflow",
			actions: func(stack *MinStack) []int {
				stack.Push(math.MaxInt32)
				stack.Push(math.MinInt32)
				minAtBottom := stack.GetMin()
				topVal := stack.Top()
				stack.Pop()
				minAfterPop := stack.GetMin()
				return []int{minAtBottom, topVal, minAfterPop}
			},
			expected: []int{math.MinInt32, math.MinInt32, math.MaxInt32},
		},
		{
			name: "Empty then refill",
			actions: func(stack *MinStack) []int {
				stack.Push(5)
				stack.Pop()
				stack.Push(10)
				return []int{stack.Top(), stack.GetMin()}
			},
			expected: []int{10, 10},
		},
	}

	for _, testCase := range testCases {
		testRunner.Run(testCase.name, func(subTest *testing.T) {
			stack := NewMinStack()
			actual := testCase.actions(stack)
			if len(actual) != len(testCase.expected) {
				subTest.Fatalf("length mismatch: got %v, want %v", actual, testCase.expected)
			}
			for idx := range actual {
				if actual[idx] != testCase.expected[idx] {
					subTest.Fatalf("at index %d: got %d, want %d (full=%v)", idx, actual[idx], testCase.expected[idx], actual)
				}
			}
		})
	}
}
