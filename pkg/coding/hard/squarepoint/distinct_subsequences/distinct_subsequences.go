package main

// NumDistinct2D [2D String DP] returns the number of distinct subsequences of s
// that equal t.
//
// State definition:
//   - dp[i][j] = number of ways to form t[:j] using a subsequence of s[:i].
//   - Base cases: dp[i][0] = 1 (empty target can always be formed by deleting all),
//     dp[0][j] = 0 for j >= 1.
//   - Transition:
//       * If s[i-1] == t[j-1]: dp[i][j] = dp[i-1][j-1] (use) + dp[i-1][j] (skip)
//       * Else:                dp[i][j] = dp[i-1][j] (skip)
//
// Time: O(len(s) * len(t)), Space: O(len(s) * len(t)).
func NumDistinct2D(s, t string) int {
	m, n := len(s), len(t)
	if n == 0 {
		return 1
	}
	if m < n {
		return 0
	}

	dp := make([][]int, m+1)
	for i := range dp {
		dp[i] = make([]int, n+1)
		dp[i][0] = 1
	}

	for i := 1; i <= m; i++ {
		for j := 1; j <= n; j++ {
			dp[i][j] = dp[i-1][j]
			if s[i-1] == t[j-1] {
				dp[i][j] += dp[i-1][j-1]
			}
		}
	}

	return dp[m][n]
}

// NumDistinct1D [1D Rolling DP] compresses the 2D table into a single slice
// dp[0..len(t)] by iterating j from right to left so dp[j-1] still holds the
// value from the previous row (i-1).
//
// Time: O(len(s) * len(t)), Space: O(len(t)).
func NumDistinct1D(s, t string) int {
	m, n := len(s), len(t)
	if n == 0 {
		return 1
	}
	if m < n {
		return 0
	}

	dp := make([]int, n+1)
	dp[0] = 1

	for i := 1; i <= m; i++ {
		for j := n; j >= 1; j-- {
			if s[i-1] == t[j-1] {
				dp[j] += dp[j-1]
			}
		}
	}

	return dp[n]
}
