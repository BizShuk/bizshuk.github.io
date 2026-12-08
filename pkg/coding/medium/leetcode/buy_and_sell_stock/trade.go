package main

// Trade [Transaction Profit] is one buy followed by one sell. Days are 0-based indices into the price series.
type Trade struct {
	BuyDay, BuyPrice   int
	SellDay, SellPrice int
}

// NewTrade builds a trade that buys on buyDay and sells on sellDay.
func NewTrade(buyDay, buyPrice, sellDay, sellPrice int) Trade {
	return Trade{BuyDay: buyDay, BuyPrice: buyPrice, SellDay: sellDay, SellPrice: sellPrice}
}

// Profit [Transaction Profit] is the gain realised by the trade.
func (trade Trade) Profit() int {
	return trade.SellPrice - trade.BuyPrice
}
