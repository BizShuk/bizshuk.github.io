package main

import "slices"

// PerfectPairs [Math Reduction + Sorting + Two Pointers] counts distinct pairs
// (i, j) with i < j such that for a = nums[i], b = nums[j]:
//   - min(|a - b|, |a + b|) <= min(|a|, |b|)
//   - max(|a - b|, |a + b|) >= max(|a|, |b|)
//
// Math proof:
// Let x = |a| and y = |b|, assuming 0 <= x <= y without loss of generality.
// Flipping the sign of a or b does not create new values—it only swaps |a - b|
// and |a + b|:
//   - Same sign (e.g. 2, 5 or -2, -5): |a - b| = y - x, |a + b| = y + x.
//   - Opposite signs (e.g. -2, 5):    |a - b| = y + x, |a + b| = y - x.
//
// Therefore, the unordered pair {|a - b|, |a + b|} is ALWAYS {y - x, y + x}.
// Since x >= 0, we have y - x <= y + x, so:
//   - min(|a - b|, |a + b|) = y - x
//   - max(|a - b|, |a + b|) = y + x
//
// Substituting into the two conditions:
//  1. y - x <= x  <==>  y <= 2x
//  2. y + x >= y  <==>  x >= 0  (always true)
//
// Edge case x = 0:
//   - (0, 0): 0 <= 2*0 (true)
//   - (0, y > 0): y <= 2*0 (false)
//
// Time: O(n log n) for sorting, O(n) for the monotonic two-pointer scan.
// Space: O(n) for absVals (use int64 for values and count to prevent overflow:
// n = 10^5 can produce up to n*(n-1)/2 ≈ 5*10^9 pairs, overflowing 32-bit int).
func PerfectPairs(nums []int) int64 {
	n := len(nums)
	absVals := make([]int64, n)
	for i, v := range nums {
		x := int64(v)
		if x < 0 {
			x = -x
		}
		absVals[i] = x
	}

	slices.Sort(absVals)

	var count int64
	left := 0
	for right := 0; right < n; right++ {
		// Maintain window [left..right] where absVals[right] <= 2 * absVals[left].
		for left < right && 2*absVals[left] < absVals[right] {
			left++
		}
		// Every index in [left..right-1] forms a valid pair with right.
		count += int64(right - left)
	}

	return count
}
