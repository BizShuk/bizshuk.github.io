package main

// DeltaScanner [Dual Kadane Delta Scan] streams server operational states and maintains the maximum
// and minimum subarray sums of flip deltas in O(1) space using dual Kadane scans.
type DeltaScanner struct {
	currentMaxDelta  int
	globalMaxDelta   int
	currentMinDelta  int
	globalMinDelta   int
	initialOnCount   int
	totalServerCount int
}

// NewDeltaScanner initializes a new DeltaScanner with empty-flip baseline (delta = 0).
func NewDeltaScanner() *DeltaScanner {
	return &DeltaScanner{
		currentMaxDelta:  0,
		globalMaxDelta:   0,
		currentMinDelta:  0,
		globalMinDelta:   0,
		initialOnCount:   0,
		totalServerCount: 0,
	}
}

// Push [Dual Kadane Delta Scan] feeds the operational status of the next server ('1' or '0').
// A '0' flipped to '1' provides a delta of +1.
// A '1' flipped to '0' provides a delta of -1.
func (scanner *DeltaScanner) Push(serverStatus byte) {
	scanner.totalServerCount++
	// [Flip Delta Mapping]
	deltaValue := -1
	if serverStatus == '0' {
		deltaValue = 1
	} else if serverStatus == '1' {
		scanner.initialOnCount++
	}

	if scanner.totalServerCount == 1 {
		scanner.currentMaxDelta = deltaValue
		scanner.currentMinDelta = deltaValue
	} else {
		// [Max Net Gain Kadane] Kadane step for maximum subarray sum
		if scanner.currentMaxDelta+deltaValue > deltaValue {
			scanner.currentMaxDelta += deltaValue
		} else {
			scanner.currentMaxDelta = deltaValue
		}

		// [Max Net Loss Kadane] Kadane step for minimum subarray sum
		if scanner.currentMinDelta+deltaValue < deltaValue {
			scanner.currentMinDelta += deltaValue
		} else {
			scanner.currentMinDelta = deltaValue
		}
	}

	// [Global Extremes Tracking] Update global extremes (capped by 0, representing the empty/no-flip choice)
	if scanner.currentMaxDelta > scanner.globalMaxDelta {
		scanner.globalMaxDelta = scanner.currentMaxDelta
	}
	if scanner.currentMinDelta < scanner.globalMinDelta {
		scanner.globalMinDelta = scanner.currentMinDelta
	}
}

// MaxDelta [Dual Kadane Delta Scan] returns the maximum achievable net change in operational servers.
func (scanner *DeltaScanner) MaxDelta() int {
	return scanner.globalMaxDelta
}

// MinDelta [Dual Kadane Delta Scan] returns the minimum achievable net change in operational servers.
func (scanner *DeltaScanner) MinDelta() int {
	return scanner.globalMinDelta
}

// InitialOnCount [Baseline Count] returns the count of servers initially operational before any flip.
func (scanner *DeltaScanner) InitialOnCount() int {
	return scanner.initialOnCount
}
