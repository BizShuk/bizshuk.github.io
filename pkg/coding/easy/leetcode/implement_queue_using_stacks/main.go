package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates Two-Stack FIFO queue operations including lazy transfer.
func Example_integration() {
	queue := NewMyQueue()
	queue.Push(1)
	queue.Push(2)

	fmt.Println("Peek():", queue.Peek())
	fmt.Println("Pop():", queue.Pop())
	fmt.Println("Empty():", queue.Empty())

	// Output:
	// Peek(): 1
	// Pop(): 1
	// Empty(): false
}
