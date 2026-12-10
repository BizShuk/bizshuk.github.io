package main

import "fmt"

func main() {
	piles := []int{3, 6, 7, 11}
	guardHours := 8
	fmt.Printf("MinEatingSpeed(%v, %d) = %d\n", piles, guardHours, MinEatingSpeed(piles, guardHours))

	tightPiles := []int{30, 11, 23, 4, 20}
	fmt.Printf("MinEatingSpeed(%v, 5) = %d\n", tightPiles, MinEatingSpeed(tightPiles, 5))
}
