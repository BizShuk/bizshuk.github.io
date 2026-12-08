package main

import "fmt"

func main() {
	heights := []int{0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1}
	fmt.Printf("Trap(%v) = %d\n", heights, Trap(heights))
}
