package main

// CountDivisionsToParity [Parity Division Count] calculates how many integer divisions by 2 are needed
// to transform a non-negative number so that its parity matches targetParity (0 for even, 1 for odd).
// Returns the division count and a boolean indicating whether the target parity is reachable.
func CountDivisionsToParity(value int, targetParity int) (int, bool) {
	if value < 0 {
		value = -value
	}
	targetParity = (targetParity%2 + 2) % 2

	if value%2 == targetParity {
		return 0, true
	}

	divisions := 0
	current := value

	for {
		if current == 0 && targetParity == 1 {
			// Zero divided by 2 remains 0, which is even and can never become odd.
			return 0, false
		}
		current /= 2
		divisions++
		if current%2 == targetParity {
			return divisions, true
		}
		if current == 0 {
			// Reached zero; if targetParity is odd, it cannot be reached.
			if targetParity == 1 {
				return 0, false
			}
			return divisions, true
		}
	}
}
