package main

// CanCross [Hash-Map DP / Range-Bound State Set] reports whether a frog
// starting at stones[0] == 0 can reach the last stone by jumping k-1, k, or k+1
// units forward, where k is the size of its previous jump.
//
// State definition:
//   - dp[pos] stores the set of all last-jump sizes k that can land on stone pos.
//   - The first jump must always have size 1 (from stone 0 to stone 1).
//
// Why storing only maxJump[pos] (a Greedy upper bound) fails:
//   - Jump sizes at the same stone do NOT dominate each other.
//   - Counterexample: stones = [0, 1, 2, 3, 4, 6, 7]
//       * Arriving at 4 with k=3 allows next jumps {2, 3, 4} -> 6 (with 2), 7 (with 3).
//       * In general, arriving with a larger k can overshoot the exact gap needed
//         by future stones while a smaller k lands on them cleanly.
//     Keeping the full reachable set dp[pos] guarantees no valid path is pruned.
//
// Time: O(n^2) worst case, Space: O(n^2).
func CanCross(stones []int) bool {
	if len(stones) == 0 || stones[0] != 0 {
		return false
	}
	if len(stones) == 1 {
		return true
	}
	if stones[1] != 1 {
		return false
	}

	target := stones[len(stones)-1]
	dp := make(map[int]map[int]struct{}, len(stones))
	for _, s := range stones {
		dp[s] = make(map[int]struct{})
	}
	dp[1][1] = struct{}{}

	for _, pos := range stones {
		if pos == 0 {
			continue
		}
		for k := range dp[pos] {
			for step := k - 1; step <= k+1; step++ {
				if step <= 0 {
					continue
				}
				next := pos + step
				if next == target {
					return true
				}
				if jumps, ok := dp[next]; ok {
					jumps[step] = struct{}{}
				}
			}
		}
	}

	return len(dp[target]) > 0
}
