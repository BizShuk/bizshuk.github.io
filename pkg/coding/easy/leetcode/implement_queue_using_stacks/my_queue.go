package main

// MyQueue [Two-Stack FIFO Queue] implements a FIFO queue using two LIFO stacks with amortized O(1) operations.
type MyQueue struct {
	inStack  []int
	outStack []int
}

// NewMyQueue initializes an empty MyQueue.
func NewMyQueue() *MyQueue {
	return &MyQueue{
		inStack:  make([]int, 0),
		outStack: make([]int, 0),
	}
}

// Push [Write Buffer] pushes value to the back of the queue in O(1) time.
func (queue *MyQueue) Push(value int) {
	queue.inStack = append(queue.inStack, value)
}

// Pop [Lazy Transfer & Read] removes the element from the front of the queue and returns it.
func (queue *MyQueue) Pop() int {
	queue.transferIfNeeded()
	frontValue := queue.outStack[len(queue.outStack)-1]
	queue.outStack = queue.outStack[:len(queue.outStack)-1]
	return frontValue
}

// Peek [Lazy Transfer & Read] returns the element at the front of the queue without removing it.
func (queue *MyQueue) Peek() int {
	queue.transferIfNeeded()
	return queue.outStack[len(queue.outStack)-1]
}

// Empty returns true if both stacks are empty.
func (queue *MyQueue) Empty() bool {
	return len(queue.inStack) == 0 && len(queue.outStack) == 0
}

func (queue *MyQueue) transferIfNeeded() {
	if len(queue.outStack) > 0 {
		return
	}
	for len(queue.inStack) > 0 {
		topIndex := len(queue.inStack) - 1
		queue.outStack = append(queue.outStack, queue.inStack[topIndex])
		queue.inStack = queue.inStack[:topIndex]
	}
}
