package main

// PalindromeExpander [Center Outward Expansion] finds the longest palindromic substring via center expansion.
type PalindromeExpander struct{}

// NewPalindromeExpander creates an expander instance.
func NewPalindromeExpander() *PalindromeExpander {
	return &PalindromeExpander{}
}

// FindLongest [Center Outward Expansion] returns the longest palindromic substring in sourceText.
func (expander *PalindromeExpander) FindLongest(sourceText string) string {
	textLength := len(sourceText)
	if textLength <= 1 {
		return sourceText
	}

	bestStartIndex := 0
	maxPalindromeLength := 1

	// [Bidirectional Center Match]
	expandAroundCenter := func(leftCursor int, rightCursor int) {
		for leftCursor >= 0 && rightCursor < textLength && sourceText[leftCursor] == sourceText[rightCursor] {
			currentLength := rightCursor - leftCursor + 1
			if currentLength > maxPalindromeLength {
				maxPalindromeLength = currentLength
				bestStartIndex = leftCursor
			}
			leftCursor--
			rightCursor++
		}
	}

	// [Odd-Even Center Sweep]
	for centerIndex := 0; centerIndex < textLength; centerIndex++ {
		// Odd-length palindromes (single-character center)
		expandAroundCenter(centerIndex, centerIndex)
		// Even-length palindromes (two-character center)
		expandAroundCenter(centerIndex, centerIndex+1)
	}

	return sourceText[bestStartIndex : bestStartIndex+maxPalindromeLength]
}
