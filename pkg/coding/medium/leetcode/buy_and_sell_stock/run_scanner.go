package main

// RunScanner [Maximal Rising Run Scan] walks a price series once and yields each maximal rising run
// as a Trade from its valley to its peak.
type RunScanner struct {
	prices       []int
	currentIndex int
}

// NewRunScanner builds a scanner positioned at the first day.
func NewRunScanner(prices []int) *RunScanner {
	return &RunScanner{prices: prices}
}

// Next [Maximal Rising Run Scan] returns the next rising run, or false when no profitable run remains.
// Flat steps never open a run; flat steps inside a run stay part of it.
func (scanner *RunScanner) Next() (Trade, bool) {
	prices, count := scanner.prices, len(scanner.prices)
	// [Valley Search]
	for scanner.currentIndex+1 < count && prices[scanner.currentIndex+1] <= prices[scanner.currentIndex] {
		scanner.currentIndex++
	}
	if scanner.currentIndex+1 >= count {
		scanner.currentIndex = count
		return Trade{}, false
	}
	buyDay := scanner.currentIndex
	// [Peak Search]
	for scanner.currentIndex+1 < count && prices[scanner.currentIndex+1] >= prices[scanner.currentIndex] {
		scanner.currentIndex++
	}
	return NewTrade(buyDay, prices[buyDay], scanner.currentIndex, prices[scanner.currentIndex]), true
}
