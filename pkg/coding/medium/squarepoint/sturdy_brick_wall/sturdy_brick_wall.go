package main

const brickWallMod = 1_000_000_007

// BuildWall [Bitmask + Row-by-Row DP] returns the number of ways to build a
// sturdy brick wall of dimensions height x width using bricks of unlimited
// supply, modulo 10^9+7. No two adjacent rows may share an internal seam.
//
// Approach:
//  1. Enumerate all valid single-row internal seam bitmasks via DFS.
//  2. Precompute adjacency compatibility: (masks[i] & masks[j]) == 0.
//  3. Roll row-by-row DP from row 1 to height.
//
// Time: O(maskCount^2 + height * maskCount^2), Space: O(maskCount^2).
func BuildWall(height int, width int, bricks []int) int {
	// [Single-Row Seam Enumeration]
	masks := buildRowMasks(width, bricks)
	maskCount := len(masks)
	if maskCount == 0 {
		return 0
	}
	if height == 1 {
		return maskCount % brickWallMod
	}

	// [Compatibility Graph Precomputation]
	compat := make([][]int, maskCount)
	for rowIdx := 0; rowIdx < maskCount; rowIdx++ {
		for prevIdx := 0; prevIdx < maskCount; prevIdx++ {
			if (masks[rowIdx] & masks[prevIdx]) == 0 {
				compat[rowIdx] = append(compat[rowIdx], prevIdx)
			}
		}
	}

	// [Rolling Row-by-Row DP]
	dp := make([]int, maskCount)
	for rowIdx := range dp {
		dp[rowIdx] = 1
	}

	next := make([]int, maskCount)
	for row := 2; row <= height; row++ {
		for rowIdx := 0; rowIdx < maskCount; rowIdx++ {
			sum := 0
			for _, prevIdx := range compat[rowIdx] {
				sum += dp[prevIdx]
				if sum >= brickWallMod {
					sum -= brickWallMod
				}
			}
			next[rowIdx] = sum
		}
		dp, next = next, dp
	}

	totalWays := 0
	for _, count := range dp {
		totalWays = (totalWays + count) % brickWallMod
	}
	return totalWays
}

// buildRowMasks [Single-Row Seam Enumeration] uses DFS/backtracking to generate
// all valid single-row layouts encoded as bitmasks of internal vertical seams
// (positions 1..width-1). Outer borders 0 and width are intentionally excluded.
func buildRowMasks(width int, bricks []int) []int {
	var masks []int

	var dfs func(pos int, mask int)
	dfs = func(pos int, mask int) {
		if pos == width {
			masks = append(masks, mask)
			return
		}
		for _, brickWidth := range bricks {
			nextPos := pos + brickWidth
			if nextPos > width {
				continue
			}
			nextMask := mask
			// Only internal seams (1..width-1) matter; nextPos == width is the right outer boundary.
			// Map seam position p to bit (p - 1) so bit 0..(width-2) represent all internal seams.
			if nextPos < width {
				nextMask |= 1 << (nextPos - 1)
			}
			dfs(nextPos, nextMask)
		}
	}

	dfs(0, 0)
	return masks
}

// CountSingleRow [Ordered Coin Change DP] counts valid single-row (height == 1)
// brick arrangements summing to width, where order matters (LC-377 pattern).
//
// Time: O(width * len(bricks)), Space: O(width).
func CountSingleRow(width int, bricks []int) int {
	dp := make([]int, width+1)
	dp[0] = 1

	for curWidth := 1; curWidth <= width; curWidth++ {
		for _, brickWidth := range bricks {
			if curWidth >= brickWidth {
				dp[curWidth] = (dp[curWidth] + dp[curWidth-brickWidth]) % brickWallMod
			}
		}
	}
	return dp[width]
}
