package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates price-time priority matching, cancellation, and BBO.
func Example_integration() {
	ob := NewOrderBook()
	ob.AddOrder(1, Buy, 50, 100)
	trades := ob.AddOrder(2, Sell, 49, 40)
	ob.AddOrder(3, Sell, 52, 25)
	bid, hasBid, ask, hasAsk := ob.GetBBO()
	fmt.Printf("Trades: %+v\n", trades)
	fmt.Printf("BBO before cancel: bid=%d(%v) ask=%d(%v)\n", bid, hasBid, ask, hasAsk)

	ob.CancelOrder(3)
	bid, hasBid, ask, hasAsk = ob.GetBBO()
	fmt.Printf("BBO after cancel:  bid=%d(%v) ask=%d(%v)\n", bid, hasBid, ask, hasAsk)
}
