package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration shows how a SortedRun checks whether it can contain a target
// and binary searches within its range.
func Example_integration() {
	nums := []int{4, 5, 6, 7, 0, 1, 2}

	left := NewSortedRun(nums, 0, 3)
	fmt.Println("left run covers 5:", left.Covers(5))
	fmt.Println("left run covers 1:", left.Covers(1))
	fmt.Println("left run finds 5 at:", left.Find(5))
	// Output:
	// left run covers 5: true
	// left run covers 1: false
	// left run finds 5 at: 1
}
