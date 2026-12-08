package main

import "fmt"

func main() {
	totalDigits, kthOrder := 4, 9
	fmt.Printf("GetPermutation(%d, %d) = %q\n", totalDigits, kthOrder, GetPermutation(totalDigits, kthOrder))
}
