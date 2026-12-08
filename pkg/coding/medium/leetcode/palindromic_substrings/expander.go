package main

// Expander [Center Outward Expansion] grows a window outward from a center while both ends match.
type Expander struct {
	inputStr string
}

// NewExpander returns an expander over inputStr.
func NewExpander(inputStr string) *Expander {
	return &Expander{inputStr: inputStr}
}

// Count [Center Outward Expansion] returns how many palindromes are centered on [leftIndex, rightIndex]:
// leftIndex == rightIndex for odd length, rightIndex == leftIndex+1 for even length.
func (expander *Expander) Count(leftIndex, rightIndex int) int {
	count := 0
	for leftIndex >= 0 && rightIndex < len(expander.inputStr) && expander.inputStr[leftIndex] == expander.inputStr[rightIndex] {
		count++
		leftIndex--
		rightIndex++
	}
	return count
}
