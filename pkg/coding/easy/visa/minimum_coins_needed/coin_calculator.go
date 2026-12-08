package main

// DenominationCalculator [Greedy Remainder Calculation] computes the optimal partition between high-value notes
// and physical coins to minimize coins dispensed.
type DenominationCalculator struct {
	noteDenomination int
}

// NewDenominationCalculator creates a calculator for a given note unit (e.g. 10).
func NewDenominationCalculator(noteDenomination int) *DenominationCalculator {
	return &DenominationCalculator{
		noteDenomination: noteDenomination,
	}
}

// CalculateMinimumCoins [Greedy Remainder Calculation] returns the fewest single-unit coins required after
// maximizing the usage of the high-value note denomination.
func (calculator *DenominationCalculator) CalculateMinimumCoins(targetAmount int) int {
	if targetAmount <= 0 {
		return 0
	}
	// [Modulo Remainder]
	return targetAmount % calculator.noteDenomination
}
