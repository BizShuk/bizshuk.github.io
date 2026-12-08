package main

// SpecialKeyboardPlanner [Copy-Paste Multiplier DP] determines the maximum characters printable using
// 4-key macro operations.
type SpecialKeyboardPlanner struct{}

// NewSpecialKeyboardPlanner creates a planner instance.
func NewSpecialKeyboardPlanner() *SpecialKeyboardPlanner {
	return &SpecialKeyboardPlanner{}
}

// ComputeMaxA [Copy-Paste Multiplier DP] calculates the maximum 'A' characters for a given keystroke quota.
func (planner *SpecialKeyboardPlanner) ComputeMaxA(keystrokeCount int) int {
	if keystrokeCount <= 6 {
		if keystrokeCount < 0 {
			return 0
		}
		return keystrokeCount
	}

	maxCharactersDP := make([]int, keystrokeCount+1)

	// [Base Single-Keystroke Initialization]
	for currentKeystroke := 1; currentKeystroke <= 6; currentKeystroke++ {
		maxCharactersDP[currentKeystroke] = currentKeystroke
	}

	// [Breakpoint Multiplier Transition]
	for currentKeystroke := 7; currentKeystroke <= keystrokeCount; currentKeystroke++ {
		maxCharactersDP[currentKeystroke] = currentKeystroke

		for breakpointIndex := 1; breakpointIndex <= currentKeystroke-3; breakpointIndex++ {
			pasteMultiplier := currentKeystroke - breakpointIndex - 1
			candidateTotal := maxCharactersDP[breakpointIndex] * pasteMultiplier
			if candidateTotal > maxCharactersDP[currentKeystroke] {
				maxCharactersDP[currentKeystroke] = candidateTotal
			}
		}
	}

	return maxCharactersDP[keystrokeCount]
}
