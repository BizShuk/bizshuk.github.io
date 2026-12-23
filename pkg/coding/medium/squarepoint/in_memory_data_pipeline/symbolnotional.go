package main

// SymbolNotional represents an aggregated notional total for a trading symbol.
type SymbolNotional struct {
	Symbol string
	Total  float64
}

// betterThan reports whether a should rank before b:
// higher Total first; on tie, lexicographically smaller Symbol first.
func betterThan(a, b SymbolNotional) bool {
	if a.Total != b.Total {
		return a.Total > b.Total
	}
	return a.Symbol < b.Symbol
}
