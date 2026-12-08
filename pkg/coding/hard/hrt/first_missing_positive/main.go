package main

import "fmt"

func main() {
	nums := []int{3, 4, -1, 1}
	fmt.Printf("FirstMissingPositive(%v) = %d\n", nums, FirstMissingPositive(nums))
}
