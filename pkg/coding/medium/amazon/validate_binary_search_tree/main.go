package main

import (
	"fmt"
)

func main() {
	Example_integration()
}

// Example_integration demonstrates BoundaryValidator and InOrderValidator checking valid and invalid BSTs.
func Example_integration() {
	validTree := TreeFromSlice([]*int{IntPtr(2), IntPtr(1), IntPtr(3)})
	invalidTree := TreeFromSlice([]*int{IntPtr(5), IntPtr(1), IntPtr(4), nil, nil, IntPtr(3), IntPtr(6)})

	boundaryValidator := NewBoundaryValidator()
	inOrderValidator := NewInOrderValidator()

	fmt.Printf("Valid tree (Boundary): %t\n", boundaryValidator.Validate(validTree))
	fmt.Printf("Valid tree (InOrder): %t\n", inOrderValidator.Validate(validTree))
	fmt.Printf("Invalid tree (Boundary): %t\n", boundaryValidator.Validate(invalidTree))
	fmt.Printf("Invalid tree (InOrder): %t\n", inOrderValidator.Validate(invalidTree))

	// Output:
	// Valid tree (Boundary): true
	// Valid tree (InOrder): true
	// Invalid tree (Boundary): false
	// Invalid tree (InOrder): false
}
