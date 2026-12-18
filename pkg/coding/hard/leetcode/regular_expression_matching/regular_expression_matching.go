package main

// IsMatch [2D Bottom-Up DP] returns true if pattern p matches the entire string s.
// Supports '.' (matches any single character) and '*' (matches zero or more of the preceding element).
func IsMatch(text string, pattern string) bool {
	textLen := len(text)
	patternLen := len(pattern)

	// dp[i][j] reports whether text[:i] matches pattern[:j].
	dp := make([][]bool, textLen+1)
	for row := range dp {
		dp[row] = make([]bool, patternLen+1)
	}

	// [Base Case: Empty Text]
	dp[0][0] = true
	for col := 2; col <= patternLen; col++ {
		if pattern[col-1] == '*' {
			dp[0][col] = dp[0][col-2]
		}
	}

	// [State Transitions]
	for row := 1; row <= textLen; row++ {
		for col := 1; col <= patternLen; col++ {
			patternChar := pattern[col-1]
			if patternChar == '*' {
				// Option 1: match zero occurrences of preceding element (skip "x*").
				dp[row][col] = dp[row][col-2]

				// Option 2: match one or more occurrences if preceding element matches text[row-1].
				precedingChar := pattern[col-2]
				if charMatches(text[row-1], precedingChar) && dp[row-1][col] {
					dp[row][col] = true
				}
			} else if charMatches(text[row-1], patternChar) {
				dp[row][col] = dp[row-1][col-1]
			}
		}
	}

	return dp[textLen][patternLen]
}

func charMatches(textChar byte, patternChar byte) bool {
	return patternChar == '.' || textChar == patternChar
}
