package main

// ModuloPairCounter [Modular Complement Counting] counts pairs (i < j) whose sum is divisible by divisor.
type ModuloPairCounter struct{}

// NewModuloPairCounter constructs a ModuloPairCounter.
func NewModuloPairCounter() *ModuloPairCounter {
	return &ModuloPairCounter{}
}

// Count [Modular Complement Counting] returns the number of pairs (i < j) with (numbers[i] + numbers[j]) % divisor == 0.
func (c *ModuloPairCounter) Count(numbers []int, divisor int) int64 {
	if divisor <= 0 || len(numbers) < 2 {
		return 0
	}
	remainderCounts := make(map[int]int64)
	var totalPairs int64

	// [Normalized Remainder & Complement Lookup]
	for i := 0; i < len(numbers); i++ {
		rem := ((numbers[i] % divisor) + divisor) % divisor
		complement := (divisor - rem) % divisor
		totalPairs += remainderCounts[complement]
		remainderCounts[rem]++
	}
	return totalPairs
}
