package main

import "sort"

// MinTapsGreedy [Upper-Bound Greedy / Jump Game II Reduction] converts each tap
// into maxReach[left] = max(right) and sweeps [0, gardenLength) tracking curEnd and farthest.
//
// Time: O(gardenLength), Space: O(gardenLength).
func MinTapsGreedy(gardenLength int, ranges []int) int {
	// [Interval Clipping & Upper-Bound Projection]
	maxReach := make([]int, gardenLength+1)
	for tapIdx, radius := range ranges {
		left := max(0, tapIdx-radius)
		right := min(gardenLength, tapIdx+radius)
		maxReach[left] = max(maxReach[left], right)
	}

	// [Jump Game II Frontier Sweep]
	taps, curEnd, farthest := 0, 0, 0
	for pos := 0; pos < gardenLength; pos++ {
		farthest = max(farthest, maxReach[pos])
		if pos > farthest {
			return -1
		}
		if pos == curEnd {
			taps++
			curEnd = farthest
			if curEnd >= gardenLength {
				return taps
			}
		}
	}
	return -1
}

// MinTapsDP [Interval Covering DP] defines dp[pos] as the minimum taps needed to
// cover [0, pos]. For each tap [left, right], it relaxes dp[pos] = min(dp[pos], dp[left]+1).
//
// Time: O(gardenLength * maxRange), Space: O(gardenLength).
func MinTapsDP(gardenLength int, ranges []int) int {
	const inf = 1 << 30
	dp := make([]int, gardenLength+1)
	for pos := 1; pos <= gardenLength; pos++ {
		dp[pos] = inf
	}

	// [Interval Covering Relaxation]
	for tapIdx, radius := range ranges {
		if radius == 0 {
			continue
		}
		left := max(0, tapIdx-radius)
		right := min(gardenLength, tapIdx+radius)
		for pos := left; pos <= right; pos++ {
			dp[pos] = min(dp[pos], dp[left]+1)
		}
	}

	if dp[gardenLength] >= inf {
		return -1
	}
	return dp[gardenLength]
}

// MinTapsSortGreedy [Sort Intervals + Greedy Sweep] builds clipped intervals
// [left, right], sorts by left ascending (right descending on ties), and each
// step picks the interval starting <= curEnd that pushes farthest the most.
//
// Time: O(gardenLength log gardenLength), Space: O(gardenLength).
func MinTapsSortGreedy(gardenLength int, ranges []int) int {
	type interval struct {
		left  int
		right int
	}

	// [Interval Clipping & Normalization]
	intervals := make([]interval, 0, len(ranges))
	for tapIdx, radius := range ranges {
		if radius == 0 {
			continue
		}
		intervals = append(intervals, interval{
			left:  max(0, tapIdx-radius),
			right: min(gardenLength, tapIdx+radius),
		})
	}

	sort.Slice(intervals, func(i, j int) bool {
		if intervals[i].left != intervals[j].left {
			return intervals[i].left < intervals[j].left
		}
		return intervals[i].right > intervals[j].right
	})

	// [Sorted Greedy Sweep]
	taps, curEnd, idx := 0, 0, 0
	for curEnd < gardenLength {
		farthest := curEnd
		for idx < len(intervals) && intervals[idx].left <= curEnd {
			farthest = max(farthest, intervals[idx].right)
			idx++
		}
		if farthest == curEnd {
			return -1 // no interval can extend past curEnd
		}
		curEnd = farthest
		taps++
	}
	return taps
}
