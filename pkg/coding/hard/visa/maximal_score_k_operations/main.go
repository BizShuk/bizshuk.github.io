package main

import "fmt"

func main() {
	nums := []int{10, 10, 10, 10, 10}
	k := 5
	result := MaxScoreKOperations(nums, k)
	fmt.Printf("Maximal Score after %d operations: %d\n", k, result)
}
