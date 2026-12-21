package main

// LengthOfLIS [Patience Sorting + Binary Search] returns the length of the
// longest strictly increasing subsequence in nums.
//
// Invariant for tails:
//   - tails[k] is the smallest possible ending value of a strictly increasing
//     subsequence of length k+1 seen so far.
//   - Because tails is strictly increasing, binary search (lower_bound) finds
//     the first index where tails[idx] >= x.
//   - Note: overwriting tails[idx] keeps previously achieved lengths intact
//     while creating smaller tails for future numbers; len(tails) is always
//     the exact LIS length, even though the slice elements themselves may not
//     form a valid subsequence from nums.
//
// Binary search loop invariant over half-open range [lo, hi):
//   - [0, lo)  are strictly < x
//   - [hi, n)  are >= x
//   - When lo == hi, lo is the first index with tails[lo] >= x (or len(tails)).
//
// Binary search gotcha (lower_bound / sort.SearchInts):
//   - Unlike exact search, it NEVER returns -1 when x is absent.
//   - If x exists: returns the first index where tails[idx] == x.
//   - If x is not found: returns the insertion index of the first element > x
//     (or len(tails) if x is greater than all elements).
//
// Time: O(n log n), Space: O(n).
func LengthOfLIS(nums []int) int {
	tails := make([]int, 0, len(nums))

	for _, x := range nums {
		lo, hi := 0, len(tails)
		for lo < hi {
			mid := lo + (hi-lo)/2
			if tails[mid] < x {
				lo = mid + 1
			} else {
				// Use mid (not mid-1) because mid could be the first element >= x.
				// For non-decreasing LIS (<=), change condition above to tails[mid] <= x.
				hi = mid
			}
		}

		if lo == len(tails) {
			tails = append(tails, x)
		} else {
			tails[lo] = x
		}
	}

	return len(tails)
}

// LengthOfLISDP [Dynamic Programming] defines dp[i] as the length of the
// longest strictly increasing subsequence ending at index i.
//
// Time: O(n^2), Space: O(n).
func LengthOfLISDP(nums []int) int {
	if len(nums) == 0 {
		return 0
	}

	n := len(nums)
	dp := make([]int, n)
	best := 1

	for i := 0; i < n; i++ {
		dp[i] = 1
		for j := 0; j < i; j++ {
			if nums[j] < nums[i] {
				dp[i] = max(dp[i], dp[j]+1)
			}
		}
		best = max(best, dp[i])
	}

	return best
}
