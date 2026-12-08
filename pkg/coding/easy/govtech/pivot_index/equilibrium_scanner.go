package main

// EquilibriumScanner [Prefix-Suffix Equilibrium Scan] locates the leftmost index where left and right prefix sums balance.
type EquilibriumScanner struct{}

// NewEquilibriumScanner constructs an EquilibriumScanner.
func NewEquilibriumScanner() *EquilibriumScanner {
	return &EquilibriumScanner{}
}

// ComputeTotalSum [Total Sum Accumulation] returns the sum of all elements in ledgerValues.
func (s *EquilibriumScanner) ComputeTotalSum(ledgerValues []int) int {
	totalSum := 0
	for i := 0; i < len(ledgerValues); i++ {
		totalSum += ledgerValues[i]
	}
	return totalSum
}

// FindPivotIndex [Prefix-Suffix Equilibrium Scan] returns the leftmost index where leftSum equals rightSum, or -1 if none exists.
func (s *EquilibriumScanner) FindPivotIndex(ledgerValues []int) int {
	// [Total Sum Accumulation]
	totalSum := s.ComputeTotalSum(ledgerValues)
	leftSum := 0
	// [Equilibrium Balance Check]
	for i := 0; i < len(ledgerValues); i++ {
		rightSum := totalSum - leftSum - ledgerValues[i]
		if leftSum == rightSum {
			return i
		}
		leftSum += ledgerValues[i]
	}
	return -1
}
