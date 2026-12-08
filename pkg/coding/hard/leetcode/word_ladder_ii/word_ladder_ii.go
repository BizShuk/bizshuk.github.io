package main

// FindLadders [Word Ladder All Shortest Paths] 尋找從 beginWord 到 endWord 的所有最短轉換序列。
// 採用 BFS 建立最短距離前驅 DAG，再以 DFS 沿著前驅節點回溯輸出所有路徑。
func FindLadders(beginWord, endWord string, wordList []string) [][]string {
	if beginWord == endWord {
		return [][]string{{beginWord}}
	}

	// [Dictionary Membership Validation]
	wordSet := make(map[string]struct{}, len(wordList))
	hasEndWord := false
	for _, word := range wordList {
		wordSet[word] = struct{}{}
		if word == endWord {
			hasEndWord = true
		}
	}
	if !hasEndWord {
		return nil
	}

	// [Wildcard Pattern Indexing] 建立單字通配符索引 (Wildcard Pattern Indexing)
	wordLength := len(beginWord)
	patternToWords := make(map[string][]string)

	addWordPatterns := func(word string) {
		bytes := []byte(word)
		for index := 0; index < wordLength; index++ {
			originalChar := bytes[index]
			bytes[index] = '*'
			pattern := string(bytes)
			patternToWords[pattern] = append(patternToWords[pattern], word)
			bytes[index] = originalChar
		}
	}

	for word := range wordSet {
		addWordPatterns(word)
	}
	addWordPatterns(beginWord)

	// [BFS Predecessor DAG] Phase 1: BFS 計算最短距離並建立前驅 DAG
	distanceMap := make(map[string]int)
	predecessorsMap := make(map[string][]string)

	queue := []string{beginWord}
	distanceMap[beginWord] = 0

	for len(queue) > 0 {
		currWord := queue[0]
		queue = queue[1:]
		currDistance := distanceMap[currWord]

		if endDistance, reached := distanceMap[endWord]; reached && currDistance >= endDistance {
			continue
		}

		bytes := []byte(currWord)
		for index := 0; index < wordLength; index++ {
			originalChar := bytes[index]
			bytes[index] = '*'
			pattern := string(bytes)
			bytes[index] = originalChar

			for _, nextWord := range patternToWords[pattern] {
				if nextWord == currWord {
					continue
				}

				nextDistance, visited := distanceMap[nextWord]
				if !visited {
					distanceMap[nextWord] = currDistance + 1
					predecessorsMap[nextWord] = append(predecessorsMap[nextWord], currWord)
					queue = append(queue, nextWord)
				} else if nextDistance == currDistance+1 {
					predecessorsMap[nextWord] = append(predecessorsMap[nextWord], currWord)
				}
			}
		}
	}

	if _, reached := distanceMap[endWord]; !reached {
		return nil
	}

	// [DFS Path Backtracking] Phase 2: DFS 沿著前驅節點回溯重構路徑
	var allLadders [][]string
	var currentPath []string

	var backtrack func(word string)
	backtrack = func(word string) {
		currentPath = append(currentPath, word)
		if word == beginWord {
			ladder := make([]string, len(currentPath))
			for i, w := range currentPath {
				ladder[len(currentPath)-1-i] = w
			}
			allLadders = append(allLadders, ladder)
		} else {
			for _, predecessor := range predecessorsMap[word] {
				backtrack(predecessor)
			}
		}
		currentPath = currentPath[:len(currentPath)-1]
	}

	backtrack(endWord)
	return allLadders
}
