package main

// LCSTableCalculator [Rolling DP Table] calculates the length of the longest common subsequence
// between two strings using space-optimized rolling dynamic programming.
type LCSTableCalculator struct{}

// NewLCSTableCalculator creates an LCS calculator.
func NewLCSTableCalculator() *LCSTableCalculator {
	return &LCSTableCalculator{}
}

// Compute [Rolling DP Table] returns the length of the LCS between firstText and secondText.
func (calculator *LCSTableCalculator) Compute(firstText string, secondText string) int {
	firstLength := len(firstText)
	secondLength := len(secondText)

	if firstLength == 0 || secondLength == 0 {
		return 0
	}

	// [Space Optimization Swap] Optimize space by ensuring secondText is the shorter string
	if firstLength < secondLength {
		firstText, secondText = secondText, firstText
		firstLength, secondLength = secondLength, firstLength
	}

	previousRow := make([]int, secondLength+1)
	currentRow := make([]int, secondLength+1)

	// [2D Recurrence Transition]
	for firstIndex := 1; firstIndex <= firstLength; firstIndex++ {
		firstChar := firstText[firstIndex-1]
		for secondIndex := 1; secondIndex <= secondLength; secondIndex++ {
			secondChar := secondText[secondIndex-1]

			if firstChar == secondChar {
				currentRow[secondIndex] = previousRow[secondIndex-1] + 1
			} else {
				topValue := previousRow[secondIndex]
				leftValue := currentRow[secondIndex-1]
				if topValue > leftValue {
					currentRow[secondIndex] = topValue
				} else {
					currentRow[secondIndex] = leftValue
				}
			}
		}

		copy(previousRow, currentRow)
	}

	return currentRow[secondLength]
}
