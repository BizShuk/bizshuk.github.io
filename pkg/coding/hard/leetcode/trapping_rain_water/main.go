package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration shows one Boundary absorbing bars (the water above a bar
// is the running max minus its height), then the scanner that runs two of them
// from both ends.
func Example_integration() {
	heights := []int{0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1}

	b := NewBoundary()
	for _, h := range heights[:4] {
		fmt.Printf("absorb %d -> water %d, level %d\n", h, b.Absorb(h), b.Level())
	}

	fmt.Println("TwoPointerScanner.Total:", NewTwoPointerScanner(heights).Total())
	// Output:
	// absorb 0 -> water 0, level 0
	// absorb 1 -> water 0, level 1
	// absorb 0 -> water 1, level 1
	// absorb 2 -> water 0, level 2
	// TwoPointerScanner.Total: 6
}
