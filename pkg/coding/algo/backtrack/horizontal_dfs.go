package backtrack

// HorizontalDFS 實作「橫軸式 DFS」（Bounded-Width Row Partitioning with Seam Bitmask）。
//
// 演算法核心概念（High-Level Explanation）：
//  1. 沿著單一橫軸（0 -> targetWidth）逐步嘗試所有可選步長（steps）。
//  2. 當累積位置 nextPos < targetWidth 時，代表在該處留下一個內部接縫（internal seam），
//     以位元遮罩 `1 << (nextPos - 1)` 記錄。
//  3. 當 pos == targetWidth 時收集完整的接縫 bitmask；若 nextPos > targetWidth 則剪枝。
//
// 適用場景：磚牆接縫枚舉（Sturdy Brick Wall）、一維有限寬度拼貼 / 分割狀態壓縮。
// 時間複雜度：O(方案數 * len(steps))，空間複雜度：O(targetWidth) 遞迴深度 + O(方案數)。
type HorizontalDFS struct{}

// NewHorizontalDFS creates a new HorizontalDFS helper.
func NewHorizontalDFS() *HorizontalDFS {
	return &HorizontalDFS{}
}

// EnumerateSeamMasks returns all internal-seam bitmasks for partitioning [0, targetWidth]
// using any combination of step sizes in steps (unlimited supply, order matters).
func (h *HorizontalDFS) EnumerateSeamMasks(targetWidth int, steps []int) []int {
	if targetWidth <= 0 || len(steps) == 0 {
		return []int{}
	}

	var masks []int
	var dfs func(pos int, mask int)
	dfs = func(pos int, mask int) {
		if pos == targetWidth {
			masks = append(masks, mask)
			return
		}
		for _, step := range steps {
			if step <= 0 {
				continue
			}
			nextPos := pos + step
			if nextPos > targetWidth {
				continue
			}
			nextMask := mask
			if nextPos < targetWidth {
				nextMask |= 1 << (nextPos - 1)
			}
			dfs(nextPos, nextMask)
		}
	}

	dfs(0, 0)
	return masks
}
