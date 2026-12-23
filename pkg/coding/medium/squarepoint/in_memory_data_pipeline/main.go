package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates streaming CSV parsing, grouping, tie-breaking, and Top-K selection.
func Example_integration() {
	raw := `timestamp,symbol,price,qty,side
2026-12-23T09:00:01Z, aapl ,190.5,10,BUY
2026-12-23T09:00:02Z,MSFT,400,bad_qty,SELL
2026-12-23T09:00:03Z,AAPL,190.0,10,SELL
2026-12-23T09:00:04Z,GOOG,190.25,20,BUY
2026-12-23T09:00:05Z,tsla,-5,10,BUY`

	fmt.Println("Sort Top-2:", TopKNotionalSort(raw, 2))
	fmt.Println("Heap Top-2:", TopKNotionalHeap(raw, 2))

	// Output:
	// Sort Top-2: [{AAPL 3805} {GOOG 3805}]
	// Heap Top-2: [{AAPL 3805} {GOOG 3805}]
}
