package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration pulls the rising runs out of the scanner one by one.
func Example_integration() {
	prices := []int{7, 1, 5, 3, 8, 6}

	s := NewRunScanner(prices)
	for {
		t, ok := s.Next()
		if !ok {
			break
		}
		fmt.Printf("run: buy day %d at %d, sell day %d at %d, profit %d\n", t.BuyDay, t.BuyPrice, t.SellDay, t.SellPrice, t.Profit())
	}

	// Output:
	// run: buy day 1 at 1, sell day 2 at 5, profit 4
	// run: buy day 3 at 3, sell day 4 at 8, profit 5
}
