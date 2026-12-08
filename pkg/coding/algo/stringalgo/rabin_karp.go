package stringalgo

// RabinKarpSearcher 實作 Rabin-Karp 滾動雜湊字串搜尋演算法（Rolling Hash）。
//
// 演算法核心概念（High-Level Explanation）：
//  1. 多項式雜湊（Polynomial Hash）：將長度為 M 的子字串視為基底乘數（Multiplier）的多項式，
//     並在 uint64 整數溢位環（相當於 mod 2^64）下計算雜湊值。
//  2. 滑動視窗常數更新（O(1) Rolling Update）：視窗向右移動一格時，扣除左端移出字元的權重值，
//     乘以乘數後加上右端移入的新字元，以 O(1) 時間推導出新視窗的雜湊值。
//  3. 雜湊碰撞檢驗：僅在當前視窗雜湊值與模式雜湊值完全相同時，才執行逐字元比對以消除雜湊衝突。
//
// 時間複雜度：平均 O(N + M)，最差 O(N * M)；額外空間複雜度 O(1)。
type RabinKarpSearcher struct {
	pattern        string
	patternHash    uint64
	highestPower   uint64
	hashMultiplier uint64
}

const (
	defaultHashMultiplier uint64 = 257
)

// NewRabinKarpSearcher creates a new RabinKarpSearcher for the given pattern.
func NewRabinKarpSearcher(pattern string) *RabinKarpSearcher {
	searcher := &RabinKarpSearcher{
		pattern:        pattern,
		hashMultiplier: defaultHashMultiplier,
	}

	patternLength := len(pattern)
	if patternLength == 0 {
		return searcher
	}

	var computedHash uint64 = 0
	var power uint64 = 1

	for index := 0; index < patternLength; index++ {
		computedHash = computedHash*searcher.hashMultiplier + uint64(pattern[index])
		if index > 0 {
			power *= searcher.hashMultiplier
		}
	}

	searcher.patternHash = computedHash
	searcher.highestPower = power
	return searcher
}

// FindFirst returns the starting index of the first occurrence of pattern in text, or -1.
func (searcher *RabinKarpSearcher) FindFirst(text string) int {
	patternLength := len(searcher.pattern)
	textLength := len(text)

	if patternLength == 0 {
		return 0
	}
	if textLength < patternLength {
		return -1
	}

	var currentWindowHash uint64 = 0
	for index := 0; index < patternLength; index++ {
		currentWindowHash = currentWindowHash*searcher.hashMultiplier + uint64(text[index])
	}

	for windowStart := 0; windowStart <= textLength-patternLength; windowStart++ {
		if currentWindowHash == searcher.patternHash {
			// Verify character by character to handle hash collisions
			if text[windowStart:windowStart+patternLength] == searcher.pattern {
				return windowStart
			}
		}

		if windowStart < textLength-patternLength {
			outgoingCharValue := uint64(text[windowStart]) * searcher.highestPower
			incomingCharValue := uint64(text[windowStart+patternLength])
			currentWindowHash = (currentWindowHash-outgoingCharValue)*searcher.hashMultiplier + incomingCharValue
		}
	}

	return -1
}

// FindAll returns all starting indices of pattern in text.
func (searcher *RabinKarpSearcher) FindAll(text string) []int {
	matches := make([]int, 0)
	patternLength := len(searcher.pattern)
	textLength := len(text)

	if patternLength == 0 || textLength < patternLength {
		return matches
	}

	var currentWindowHash uint64 = 0
	for index := 0; index < patternLength; index++ {
		currentWindowHash = currentWindowHash*searcher.hashMultiplier + uint64(text[index])
	}

	for windowStart := 0; windowStart <= textLength-patternLength; windowStart++ {
		if currentWindowHash == searcher.patternHash {
			if text[windowStart:windowStart+patternLength] == searcher.pattern {
				matches = append(matches, windowStart)
			}
		}

		if windowStart < textLength-patternLength {
			outgoingCharValue := uint64(text[windowStart]) * searcher.highestPower
			incomingCharValue := uint64(text[windowStart+patternLength])
			currentWindowHash = (currentWindowHash-outgoingCharValue)*searcher.hashMultiplier + incomingCharValue
		}
	}

	return matches
}
