package dp

// LongestCommonSubsequence 實作最長公共子序列動態規劃演算法（LCS）。
//
// 演算法核心概念（High-Level Explanation）：
// 1. 二維狀態表定義：令 dpTable[i][j] 表示 sequenceA 前 i 個字元與 sequenceB 前 j 個字元的 LCS 長度。
// 2. 狀態轉移：
//   - 若字元相同（A[i-1] == B[j-1]）：dpTable[i][j] = dpTable[i-1][j-1] + 1。
//   - 若字元不同：dpTable[i][j] = max(dpTable[i-1][j], dpTable[i][j-1])。
//
// 3. 子序列重建：自表格右下角向左上角倒推走訪，在兩字元相符時將其收集入解答中。
// 時間複雜度：O(M * N)；空間複雜度為 O(M * N)（長度查詢可壓縮為 O(min(M, N))）。
type LongestCommonSubsequence struct{}

// NewLCS creates a new LongestCommonSubsequence solver.
func NewLCS() *LongestCommonSubsequence {
	return &LongestCommonSubsequence{}
}

// Length returns the length of the longest common subsequence between sequenceA and sequenceB.
func (solver *LongestCommonSubsequence) Length(sequenceA, sequenceB string) int {
	lengthA := len(sequenceA)
	lengthB := len(sequenceB)

	if lengthA == 0 || lengthB == 0 {
		return 0
	}

	dpTable := make([][]int, lengthA+1)
	for rowIndex := range dpTable {
		dpTable[rowIndex] = make([]int, lengthB+1)
	}

	for indexA := 1; indexA <= lengthA; indexA++ {
		for indexB := 1; indexB <= lengthB; indexB++ {
			if sequenceA[indexA-1] == sequenceB[indexB-1] {
				dpTable[indexA][indexB] = dpTable[indexA-1][indexB-1] + 1
			} else {
				topValue := dpTable[indexA-1][indexB]
				leftValue := dpTable[indexA][indexB-1]
				if topValue > leftValue {
					dpTable[indexA][indexB] = topValue
				} else {
					dpTable[indexA][indexB] = leftValue
				}
			}
		}
	}

	return dpTable[lengthA][lengthB]
}

// Reconstruct finds and returns a longest common subsequence string between sequenceA and sequenceB.
func (solver *LongestCommonSubsequence) Reconstruct(sequenceA, sequenceB string) string {
	lengthA := len(sequenceA)
	lengthB := len(sequenceB)

	if lengthA == 0 || lengthB == 0 {
		return ""
	}

	dpTable := make([][]int, lengthA+1)
	for rowIndex := range dpTable {
		dpTable[rowIndex] = make([]int, lengthB+1)
	}

	for indexA := 1; indexA <= lengthA; indexA++ {
		for indexB := 1; indexB <= lengthB; indexB++ {
			if sequenceA[indexA-1] == sequenceB[indexB-1] {
				dpTable[indexA][indexB] = dpTable[indexA-1][indexB-1] + 1
			} else {
				topValue := dpTable[indexA-1][indexB]
				leftValue := dpTable[indexA][indexB-1]
				if topValue > leftValue {
					dpTable[indexA][indexB] = topValue
				} else {
					dpTable[indexA][indexB] = leftValue
				}
			}
		}
	}

	// Backtrack to extract the actual common characters
	characters := make([]byte, 0, dpTable[lengthA][lengthB])
	traceA := lengthA
	traceB := lengthB

	for traceA > 0 && traceB > 0 {
		if sequenceA[traceA-1] == sequenceB[traceB-1] {
			characters = append(characters, sequenceA[traceA-1])
			traceA--
			traceB--
		} else if dpTable[traceA-1][traceB] >= dpTable[traceA][traceB-1] {
			traceA--
		} else {
			traceB--
		}
	}

	// Reverse characters
	leftIndex := 0
	rightIndex := len(characters) - 1
	for leftIndex < rightIndex {
		characters[leftIndex], characters[rightIndex] = characters[rightIndex], characters[leftIndex]
		leftIndex++
		rightIndex--
	}

	return string(characters)
}
