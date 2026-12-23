package main

// Side represents the direction of a limit order.
type Side int

const (
	Buy Side = iota
	Sell
)

// Order [Order Representation] represents a resting limit order in the order book.
type Order struct {
	ID        int
	Side      Side
	Price     int
	Qty       int
	Seq       uint64 // monotonic arrival sequence for strict FIFO tie-breaking
	Cancelled bool
}
