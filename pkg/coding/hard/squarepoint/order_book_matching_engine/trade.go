package main

// Trade [Execution Record] records an executed fill between a resting maker order
// and an incoming taker.
type Trade struct {
	MakerID int
	TakerID int
	Price   int // always executed at the resting (maker) order's price
	Qty     int
}
