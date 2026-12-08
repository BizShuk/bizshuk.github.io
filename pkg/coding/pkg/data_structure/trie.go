package data_structure

// TrieNode represents a single character node in a lowercase 26-character Trie.
type TrieNode struct {
	children [26]*TrieNode
	count    int  // Number of inserted words that share this prefix
	isEnd    bool // Marks end of a valid word
}

// Trie is an algorithmic prefix tree for lowercase English words ('a'-'z').
type Trie struct {
	root *TrieNode
}

// NewTrie constructs an empty Trie.
func NewTrie() *Trie {
	return &Trie{
		root: &TrieNode{},
	}
}

// Insert adds a word into the Trie.
func (trie *Trie) Insert(word string) {
	curr := trie.root
	for index := 0; index < len(word); index++ {
		charIndex := word[index] - 'a'
		// 忽略非小寫英文字元 ('a'-'z')
		if charIndex >= 26 {
			continue // ignore characters outside 'a'-'z'
		}
		// 若該字元子節點尚未建立，動態建立新 TrieNode
		if curr.children[charIndex] == nil {
			curr.children[charIndex] = &TrieNode{}
		}
		curr = curr.children[charIndex]
		curr.count++
	}
	curr.isEnd = true
}

// Search returns true if the complete word exists in the Trie.
func (trie *Trie) Search(word string) bool {
	curr := trie.root
	for index := 0; index < len(word); index++ {
		charIndex := word[index] - 'a'
		// 若字元超出範圍或路徑不存在，代表該單字不存在於 Trie 中
		if charIndex >= 26 || curr.children[charIndex] == nil {
			return false
		}
		curr = curr.children[charIndex]
	}
	return curr.isEnd
}

// StartsWith returns true if there is any word in the Trie that starts with the given prefix.
func (trie *Trie) StartsWith(prefix string) bool {
	curr := trie.root
	for index := 0; index < len(prefix); index++ {
		charIndex := prefix[index] - 'a'
		// 若字元超出範圍或前綴路徑中斷，代表無符合該前綴之字串
		if charIndex >= 26 || curr.children[charIndex] == nil {
			return false
		}
		curr = curr.children[charIndex]
	}
	return true
}

// FindCount returns the number of words that share the given prefix.
func (trie *Trie) FindCount(prefix string) int {
	curr := trie.root
	for index := 0; index < len(prefix); index++ {
		charIndex := prefix[index] - 'a'
		// 若字元超出範圍或前綴路徑不存在，共享此前綴的單字數為 0
		if charIndex >= 26 || curr.children[charIndex] == nil {
			return 0
		}
		curr = curr.children[charIndex]
	}
	return curr.count
}
