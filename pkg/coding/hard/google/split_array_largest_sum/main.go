package main

import "fmt"

func main() {
	nums := []int{7, 2, 5, 10, 8}
	partitions := 2
	fmt.Printf("SplitArray(%v, %d) = %d\n", nums, partitions, SplitArray(nums, partitions))
}
