package main

// MinWindow finds the smallest substring of source containing all characters of target.
func MinWindow(source, target string) string {
	if len(target) == 0 || len(source) < len(target) {
		return ""
	}

	var needCount [128]int
	requiredUnique := 0
	for idx := 0; idx < len(target); idx++ {
		ch := target[idx]
		if needCount[ch] == 0 {
			requiredUnique++
		}
		needCount[ch]++
	}

	var windowCount [128]int
	formedUnique := 0
	bestStart, bestLen := 0, len(source)+1
	left := 0

	for right := 0; right < len(source); right++ {
		rightChar := source[right]
		windowCount[rightChar]++
		if needCount[rightChar] > 0 && windowCount[rightChar] == needCount[rightChar] {
			formedUnique++
		}

		for formedUnique == requiredUnique {
			currentLen := right - left + 1
			if currentLen < bestLen {
				bestLen = currentLen
				bestStart = left
			}

			leftChar := source[left]
			windowCount[leftChar]--
			if needCount[leftChar] > 0 && windowCount[leftChar] < needCount[leftChar] {
				formedUnique--
			}
			left++
		}
	}

	if bestLen > len(source) {
		return ""
	}
	return source[bestStart : bestStart+bestLen]
}
