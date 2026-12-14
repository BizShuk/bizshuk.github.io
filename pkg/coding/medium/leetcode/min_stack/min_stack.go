package main

// MinStack [Auxiliary State-Tracking Stack] supports Push, Pop, Top, and GetMin in strict O(1) time.
type MinStack struct {
	valueStack []int
	minStack   []int
}

// NewMinStack initializes an empty MinStack.
func NewMinStack() *MinStack {
	return &MinStack{
		valueStack: make([]int, 0),
		minStack:   make([]int, 0),
	}
}

// Push [Running Minimum Tracking] pushes val onto the stack and records the running minimum at this depth.
func (stack *MinStack) Push(val int) {
	stack.valueStack = append(stack.valueStack, val)

	runningMin := val
	if len(stack.minStack) > 0 {
		previousMin := stack.minStack[len(stack.minStack)-1]
		if previousMin < runningMin {
			runningMin = previousMin
		}
	}
	stack.minStack = append(stack.minStack, runningMin)
}

// Pop [Synchronized Pop] removes the top element and restores the previous running minimum.
func (stack *MinStack) Pop() {
	if len(stack.valueStack) == 0 {
		return
	}
	stack.valueStack = stack.valueStack[:len(stack.valueStack)-1]
	stack.minStack = stack.minStack[:len(stack.minStack)-1]
}

// Top returns the top element of the stack.
func (stack *MinStack) Top() int {
	return stack.valueStack[len(stack.valueStack)-1]
}

// GetMin returns the minimum element currently in the stack in O(1) time.
func (stack *MinStack) GetMin() int {
	return stack.minStack[len(stack.minStack)-1]
}
