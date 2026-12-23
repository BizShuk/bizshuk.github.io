package main

import (
	"math"
	"strconv"
	"strings"
)

// isBlankRecord reports whether all fields in a CSV record are empty or whitespace.
func isBlankRecord(rec []string) bool {
	for _, field := range rec {
		if strings.TrimSpace(field) != "" {
			return false
		}
	}
	return true
}

// trimFields returns a copy of rec with surrounding whitespace removed.
func trimFields(rec []string) []string {
	out := make([]string, len(rec))
	for i, field := range rec {
		out[i] = strings.TrimSpace(field)
	}
	return out
}

// parsePositive parses a finite number greater than zero.
func parsePositive(field string) (float64, bool) {
	v, err := strconv.ParseFloat(strings.TrimSpace(field), 64)
	// ParseFloat accepts "NaN" and "Inf" without returning an error.
	if err != nil || math.IsNaN(v) || math.IsInf(v, 0) || v <= 0 {
		return 0, false
	}
	return v, true
}
