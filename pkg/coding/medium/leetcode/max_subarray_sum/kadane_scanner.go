package main

// KadaneScanner [Kadane Streaming Scan] streams elements and keeps the best span ending at the last
// element and the best span seen so far. It uses O(1) space.
type KadaneScanner struct {
	currentSpan Span
	bestSpan    Span
	totalCount  int
}

// NewKadaneScanner builds an empty scanner.
func NewKadaneScanner() *KadaneScanner {
	return &KadaneScanner{}
}

// Push [Kadane Streaming Scan] feeds the next element. A negative running span is dropped and the
// span restarts at value; ties keep the earliest best span.
func (scanner *KadaneScanner) Push(value int) {
	currIndex := scanner.totalCount
	scanner.totalCount++
	// [Restart Or Extend Current Span]
	if currIndex == 0 || scanner.currentSpan.Sum < 0 {
		scanner.currentSpan = NewSpan(currIndex, value)
	} else {
		scanner.currentSpan = scanner.currentSpan.Extend(currIndex, value)
	}
	// [Update Best Span]
	if currIndex == 0 || scanner.currentSpan.Sum > scanner.bestSpan.Sum {
		scanner.bestSpan = scanner.currentSpan
	}
}

// Best [Kadane Streaming Scan] returns the best span seen, or false when nothing was pushed.
func (scanner *KadaneScanner) Best() (Span, bool) {
	return scanner.bestSpan, scanner.totalCount > 0
}
