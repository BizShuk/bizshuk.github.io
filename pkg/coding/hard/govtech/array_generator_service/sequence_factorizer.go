package main

// SequenceFactorizer [Arithmetic Progression Factorization] counts valid positive starting values via arithmetic progression factorization.
type SequenceFactorizer struct{}

// NewSequenceFactorizer constructs a SequenceFactorizer.
func NewSequenceFactorizer() *SequenceFactorizer {
	return &SequenceFactorizer{}
}

// CountValidStarts [Arithmetic Progression Factorization] returns how many positive integers k satisfy m*(2k + m - 1) = 2*targetSum.
func (f *SequenceFactorizer) CountValidStarts(targetSum int64) int {
	if targetSum <= 0 {
		return 0
	}

	doubleTarget := 2 * targetSum
	validCount := 0

	// [Divisor Bound Enumeration]
	for termCount := int64(1); termCount*termCount < doubleTarget; termCount++ {
		if doubleTarget%termCount != 0 {
			continue
		}
		// [Starting Value Parity Check]
		quotient := doubleTarget / termCount
		numerator := quotient - termCount + 1
		if numerator > 0 && numerator%2 == 0 {
			validCount++
		}
	}
	return validCount
}
