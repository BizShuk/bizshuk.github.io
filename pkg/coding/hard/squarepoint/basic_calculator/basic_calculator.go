package main

// Calculate [Stack & Sign Context] evaluates a valid expression containing
// non-negative integers, '+', '-' (binary or unary), '(', ')', and spaces.
func Calculate(expr string) int {
	result := 0
	sign := 1
	var stack []int

	// [Single-Pass Parser]
	for idx := 0; idx < len(expr); idx++ {
		ch := expr[idx]
		switch {
		case ch >= '0' && ch <= '9':
			num := 0
			for idx < len(expr) && expr[idx] >= '0' && expr[idx] <= '9' {
				num = num*10 + int(expr[idx]-'0')
				idx++
			}
			idx-- // Step back so the outer loop's idx++ lands on the next non-digit.
			result += sign * num

		case ch == '+':
			sign = 1

		case ch == '-':
			sign = -1

		case ch == '(':
			// Save outer running total and sign before evaluating the nested expression.
			stack = append(stack, result, sign)
			result = 0
			sign = 1

		case ch == ')':
			prevSign := stack[len(stack)-1]
			prevResult := stack[len(stack)-2]
			stack = stack[:len(stack)-2]
			result = prevResult + prevSign*result
		}
		// Spaces are skipped implicitly.
	}

	return result
}
