package main

import "fmt"

func main() {
	sample := []int{4, 6, 8}
	result := CalculateMinParityOperations(sample)
	fmt.Printf("Alternating Parity Operations for %v: %d\n", sample, result)
}
