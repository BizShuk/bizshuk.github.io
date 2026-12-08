package main

import "fmt"

// Example_wordLadderII 展示 Word Ladder II 透過 BFS 建立前驅 DAG 再以 DFS 回溯輸出所有最短路徑。
func Example_wordLadderII() {
	beginWord := "hit"
	endWord := "cog"
	wordList := []string{"hot", "dot", "dog", "lot", "log", "cog"}

	ladders := FindLadders(beginWord, endWord, wordList)
	fmt.Printf("Total shortest ladders: %d\n", len(ladders))
	for _, ladder := range ladders {
		fmt.Println(ladder)
	}

	disconnected := FindLadders("hit", "cog", []string{"hot", "dot"})
	fmt.Printf("Disconnected ladders: %d\n", len(disconnected))
	// Output:
	// Total shortest ladders: 2
	// [hit hot dot dog cog]
	// [hit hot lot log cog]
	// Disconnected ladders: 0
}
