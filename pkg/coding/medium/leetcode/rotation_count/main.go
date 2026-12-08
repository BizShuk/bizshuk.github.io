package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration shows that RotationPivot's binary search finds the pivot index.
func Example_integration() {
	arr := []int{15, 18, 2, 3, 6, 12}
	fmt.Println("pivot index:", NewRotationPivot(arr).Index())
	// Output:
	// pivot index: 2
}
