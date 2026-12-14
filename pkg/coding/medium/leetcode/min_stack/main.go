package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates MinStack tracking running minimums across pushes and pops.
func Example_integration() {
	stack := NewMinStack()
	stack.Push(-2)
	stack.Push(0)
	stack.Push(-3)

	fmt.Println("GetMin():", stack.GetMin())
	stack.Pop()
	fmt.Println("Top():", stack.Top())
	fmt.Println("GetMin():", stack.GetMin())

	// Output:
	// GetMin(): -3
	// Top(): 0
	// GetMin(): -2
}
