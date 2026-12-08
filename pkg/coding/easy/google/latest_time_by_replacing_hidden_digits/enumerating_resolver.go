package main

import "fmt"

// EnumeratingResolver [Reverse Time Enumeration] counts down from 23:59 and returns the first time matching the pattern.
type EnumeratingResolver struct{}

// NewEnumeratingResolver creates an EnumeratingResolver.
func NewEnumeratingResolver() *EnumeratingResolver {
	return &EnumeratingResolver{}
}

// Resolve [Reverse Time Enumeration] returns the latest matching time, or "" when none matches.
func (r *EnumeratingResolver) Resolve(clockPattern string) string {
	for minuteOfDay := 24*60 - 1; minuteOfDay >= 0; minuteOfDay-- {
		candidate := fmt.Sprintf("%02d:%02d", minuteOfDay/60, minuteOfDay%60)
		if matchesPattern(candidate, clockPattern) {
			return candidate
		}
	}
	return ""
}

// [Wildcard Pattern Match]
func matchesPattern(candidate, clockPattern string) bool {
	for position := 0; position < len(clockPattern); position++ {
		if clockPattern[position] != hiddenDigit && clockPattern[position] != candidate[position] {
			return false
		}
	}
	return true
}
