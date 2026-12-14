package main

import "testing"

func TestMyQueue(testRunner *testing.T) {
	testCases := []struct {
		name     string
		actions  func(queue *MyQueue) ([]int, bool)
		expected []int
		emptyEnd bool
	}{
		{
			name: "LeetCode example",
			actions: func(queue *MyQueue) ([]int, bool) {
				queue.Push(1)
				queue.Push(2)
				peeked := queue.Peek()
				popped := queue.Pop()
				return []int{peeked, popped}, queue.Empty()
			},
			expected: []int{1, 1},
			emptyEnd: false,
		},
		{
			name: "Interleaved pushes and pops preserve FIFO order",
			actions: func(queue *MyQueue) ([]int, bool) {
				queue.Push(1)
				queue.Push(2)
				first := queue.Pop() // triggers transfer; outStack now has [2]
				queue.Push(3)        // stays in inStack while outStack is non-empty
				second := queue.Peek()
				third := queue.Pop()
				fourth := queue.Pop() // triggers second transfer for 3
				return []int{first, second, third, fourth}, queue.Empty()
			},
			expected: []int{1, 2, 2, 3},
			emptyEnd: true,
		},
		{
			name: "Single element round trip",
			actions: func(queue *MyQueue) ([]int, bool) {
				queue.Push(9)
				val := queue.Pop()
				return []int{val}, queue.Empty()
			},
			expected: []int{9},
			emptyEnd: true,
		},
	}

	for _, testCase := range testCases {
		testRunner.Run(testCase.name, func(subTest *testing.T) {
			queue := NewMyQueue()
			actual, isEmpty := testCase.actions(queue)
			if isEmpty != testCase.emptyEnd {
				subTest.Fatalf("Empty() mismatch: got %v, want %v", isEmpty, testCase.emptyEnd)
			}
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
