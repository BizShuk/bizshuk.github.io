package main

import "fmt"

func main() {
	intervals := [][]int{{1, 3}, {2, 6}, {8, 10}, {15, 18}}
	fmt.Printf("Merge(%v) = %v\n", intervals, Merge(intervals))
}
