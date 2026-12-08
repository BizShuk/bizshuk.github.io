package stringalgo

// KMPSearcher 實作 Knuth-Morris-Pratt (KMP) 字串搜尋演算法。
//
// 演算法核心概念（High-Level Explanation）：
//  1. 前綴表預處理（LPS / Prefix Table）：分析模式字串自身結構，計算出每個位置前綴的
//     「最長真前綴亦為後綴長度（Longest Proper Prefix which is also Suffix）」。
//  2. 指標不回溯（Failure-driven Matching）：遍歷文本字串時若發生字元不匹配，文本指標不往回退，
//     而是藉由前綴表將模式字串直接跳位至最長已知可匹配前綴之後繼續比對。
//
// 時間複雜度：預處理 O(M)，搜尋階段 O(N)，整體時間為線性 O(N + M)；額外空間複雜度 O(M)。
type KMPSearcher struct {
	pattern     string
	prefixTable []int
}

// NewKMPSearcher precomputes the prefix table for the specified pattern.
func NewKMPSearcher(pattern string) *KMPSearcher {
	searcher := &KMPSearcher{
		pattern: pattern,
	}
	searcher.computePrefixTable()
	return searcher
}

func (searcher *KMPSearcher) computePrefixTable() {
	patternLength := len(searcher.pattern)
	if patternLength == 0 {
		searcher.prefixTable = []int{}
		return
	}

	searcher.prefixTable = make([]int, patternLength)
	searcher.prefixTable[0] = 0

	prefixMatchLength := 0
	for scanIndex := 1; scanIndex < patternLength; scanIndex++ {
		for prefixMatchLength > 0 && searcher.pattern[scanIndex] != searcher.pattern[prefixMatchLength] {
			prefixMatchLength = searcher.prefixTable[prefixMatchLength-1]
		}

		if searcher.pattern[scanIndex] == searcher.pattern[prefixMatchLength] {
			prefixMatchLength++
		}
		searcher.prefixTable[scanIndex] = prefixMatchLength
	}
}

// PrefixTable returns a copy of the computed LPS (Longest Prefix Suffix) table.
func (searcher *KMPSearcher) PrefixTable() []int {
	copiedTable := make([]int, len(searcher.prefixTable))
	copy(copiedTable, searcher.prefixTable)
	return copiedTable
}

// FindFirst returns the starting index of the first occurrence of pattern in text,
// or -1 if pattern is not found.
func (searcher *KMPSearcher) FindFirst(text string) int {
	patternLength := len(searcher.pattern)
	textLength := len(text)

	if patternLength == 0 {
		return 0
	}
	if textLength < patternLength {
		return -1
	}

	patternMatchedCount := 0
	for textIndex := 0; textIndex < textLength; textIndex++ {
		for patternMatchedCount > 0 && text[textIndex] != searcher.pattern[patternMatchedCount] {
			patternMatchedCount = searcher.prefixTable[patternMatchedCount-1]
		}

		if text[textIndex] == searcher.pattern[patternMatchedCount] {
			patternMatchedCount++
		}

		if patternMatchedCount == patternLength {
			return textIndex - patternLength + 1
		}
	}

	return -1
}

// FindAll returns all starting indices where pattern occurs in text.
func (searcher *KMPSearcher) FindAll(text string) []int {
	matches := make([]int, 0)
	patternLength := len(searcher.pattern)
	textLength := len(text)

	if patternLength == 0 || textLength < patternLength {
		return matches
	}

	patternMatchedCount := 0
	for textIndex := 0; textIndex < textLength; textIndex++ {
		for patternMatchedCount > 0 && text[textIndex] != searcher.pattern[patternMatchedCount] {
			patternMatchedCount = searcher.prefixTable[patternMatchedCount-1]
		}

		if text[textIndex] == searcher.pattern[patternMatchedCount] {
			patternMatchedCount++
		}

		if patternMatchedCount == patternLength {
			startingIndex := textIndex - patternLength + 1
			matches = append(matches, startingIndex)
			patternMatchedCount = searcher.prefixTable[patternMatchedCount-1]
		}
	}

	return matches
}
