package main

// CenterSweep [Odd-Even Center Sweep] visits all 2*length-1 centers of inputStr, each letter and each gap.
type CenterSweep struct {
	length   int
	expander *Expander
}

// NewCenterSweep returns a sweep over inputStr.
func NewCenterSweep(inputStr string) *CenterSweep {
	return &CenterSweep{length: len(inputStr), expander: NewExpander(inputStr)}
}

// Total [Odd-Even Center Sweep] returns the number of palindromic substrings across all centers.
func (sweep *CenterSweep) Total() int {
	total := 0
	for centerIndex := range sweep.length {
		// [Center Outward Expansion]
		total += sweep.expander.Count(centerIndex, centerIndex)
		total += sweep.expander.Count(centerIndex, centerIndex+1)
	}
	return total
}
