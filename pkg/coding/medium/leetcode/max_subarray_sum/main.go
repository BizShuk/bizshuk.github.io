package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration streams the array through the scanner by hand.
func Example_integration() {
	nums := []int{-2, 1, -3, 4, -1, 2, 1, -5, 4}

	scanner := NewKadaneScanner()
	for _, value := range nums {
		scanner.Push(value)
	}
	best, ok := scanner.Best()
	fmt.Printf("scanner best: %+v ok=%v\n", best, ok)
	// Output:
	// scanner best: {Start:3 End:6 Sum:6} ok=true
}
