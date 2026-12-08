package main

// ConsecutiveSequenceFactorizer [Arithmetic Progression Factorization] counts the number of valid representations
// of targetSum as the sum of consecutive positive integers.
type ConsecutiveSequenceFactorizer struct{}

// NewConsecutiveSequenceFactorizer creates a factorizer instance.
func NewConsecutiveSequenceFactorizer() *ConsecutiveSequenceFactorizer {
	return &ConsecutiveSequenceFactorizer{}
}

// CountWays [Arithmetic Progression Factorization] counts how many positive integer sequences sum up to targetSum.
func (factorizer *ConsecutiveSequenceFactorizer) CountWays(targetSum int) int {
	if targetSum <= 0 {
		return 0
	}

	validScheduleCount := 0
	targetValue64 := int64(targetSum)

	// [Triangular Offset Bound Check] k represents the number of consecutive integers in the sequence
	for sequenceLength := int64(1); ; sequenceLength++ {
		triangularOffset := sequenceLength * (sequenceLength - 1) / 2
		if triangularOffset >= targetValue64 {
			break
		}

		// [Starting Term Divisibility Check]
		numerator := targetValue64 - triangularOffset
		if numerator%sequenceLength == 0 {
			validScheduleCount++
		}
	}

	return validScheduleCount
}
