package main

import "strings"

// MinRemoveToMakeValid removes the minimum parentheses to make input valid.
func MinRemoveToMakeValid(input string) string {
	openStack := make([]int, 0, len(input))
	removeMask := make([]bool, len(input))

	for idx := 0; idx < len(input); idx++ {
		switch input[idx] {
		case '(':
			openStack = append(openStack, idx)
		case ')':
			if len(openStack) == 0 {
				removeMask[idx] = true
			} else {
				openStack = openStack[:len(openStack)-1]
			}
		}
	}

	for _, unmatchedIdx := range openStack {
		removeMask[unmatchedIdx] = true
	}

	var builder strings.Builder
	builder.Grow(len(input))
	for idx := 0; idx < len(input); idx++ {
		if !removeMask[idx] {
			builder.WriteByte(input[idx])
		}
	}
	return builder.String()
}
