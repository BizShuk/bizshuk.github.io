package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates stack-based expression evaluation for Basic Calculator.
func Example_integration() {
	fmt.Println("1 + 1:", Calculate("1 + 1"))
	fmt.Println("2-1 + 2:", Calculate(" 2-1 + 2 "))
	fmt.Println("(1+(4+5+2)-3)+(6+8):", Calculate("(1+(4+5+2)-3)+(6+8)"))
	fmt.Println("-(3 + (4 + 5)):", Calculate("-(3 + (4 + 5))"))

	// Output:
	// 1 + 1: 2
	// 2-1 + 2: 3
	// (1+(4+5+2)-3)+(6+8): 23
	// -(3 + (4 + 5)): -12
}
