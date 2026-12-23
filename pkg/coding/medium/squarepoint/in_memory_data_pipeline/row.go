package main

// Row is one valid trade record: timestamp,symbol,price,qty,side.
type Row struct {
	Timestamp string
	Symbol    string
	Price     float64
	Qty       float64
	Side      string
}

// Notional returns the traded value of the row.
func (r Row) Notional() float64 {
	return r.Price * r.Qty
}
