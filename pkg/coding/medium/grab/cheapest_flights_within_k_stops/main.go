package main

import "fmt"

func main() {
	flights := [][]int{{0, 1, 100}, {1, 2, 100}, {2, 0, 100}, {1, 3, 600}, {2, 3, 200}}
	fmt.Printf("FindCheapestPrice(0 -> 3, maxStops=1) = %d\n", FindCheapestPrice(4, flights, 0, 3, 1))
}
