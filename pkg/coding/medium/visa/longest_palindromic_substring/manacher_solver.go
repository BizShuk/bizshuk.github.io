package main

// ManacherSolver [Manacher Palindrome Expansion] finds the longest palindromic substring in O(N) time and O(N) space.
type ManacherSolver struct{}

// NewManacherSolver creates a new ManacherSolver instance.
func NewManacherSolver() *ManacherSolver {
	return &ManacherSolver{}
}

// FindLongest [Manacher Palindrome Expansion] returns the longest palindromic substring using Manacher's Algorithm.
func (solver *ManacherSolver) FindLongest(sourceText string) string {
	textLength := len(sourceText)
	if textLength <= 1 {
		return sourceText
	}

	// [Sentinel Boundary Transformation] Transform sourceText to transformed string:
	// e.g., "aba" -> "^#a#b#a#$"
	// '^' and '$' act as distinct boundaries to eliminate index bounds checking.
	transformedLength := 2*textLength + 3
	transformed := make([]byte, transformedLength)
	transformed[0] = '^'
	transformed[1] = '#'
	for index := 0; index < textLength; index++ {
		transformed[2*index+2] = sourceText[index]
		transformed[2*index+3] = '#'
	}
	transformed[transformedLength-1] = '$'

	// radius[i] represents the radius of the palindrome centered at transformed[i]
	radius := make([]int, transformedLength)
	centerIndex := 0
	rightBoundary := 0

	maxRadius := 0
	bestCenterInTransformed := 0

	for currentIndex := 1; currentIndex < transformedLength-1; currentIndex++ {
		mirrorIndex := 2*centerIndex - currentIndex

		// [Mirror Radius Initialization]
		if rightBoundary > currentIndex {
			if rightBoundary-currentIndex < radius[mirrorIndex] {
				radius[currentIndex] = rightBoundary - currentIndex
			} else {
				radius[currentIndex] = radius[mirrorIndex]
			}
		}

		// [Rightward Boundary Expansion] Attempt to expand palindrome centered at currentIndex
		for transformed[currentIndex+(radius[currentIndex]+1)] == transformed[currentIndex-(radius[currentIndex]+1)] {
			radius[currentIndex]++
		}

		// [Center & Horizon Update] Update center and boundary if palindrome expanded past rightBoundary
		if currentIndex+radius[currentIndex] > rightBoundary {
			centerIndex = currentIndex
			rightBoundary = currentIndex + radius[currentIndex]
		}

		// Track maximum palindrome radius found
		if radius[currentIndex] > maxRadius {
			maxRadius = radius[currentIndex]
			bestCenterInTransformed = currentIndex
		}
	}

	// [Original Index Mapping] Map transformed string center and radius back to sourceText indices:
	// In transformed string, original character index `k` is at `2*k + 2`.
	// Start index in transformed string is `bestCenterInTransformed - maxRadius`.
	// Since boundaries and '#' are interleaved, original startIndex = (bestCenterInTransformed - maxRadius) / 2.
	startIndex := (bestCenterInTransformed - maxRadius) / 2
	return sourceText[startIndex : startIndex+maxRadius]
}
