package data_structure

const defaultBinaryTrieBitWidth = 30

// BinaryTrieNode represents a node in the binary trie for XOR bitwise queries.
type BinaryTrieNode struct {
	children [2]*BinaryTrieNode
}

// BinaryTrie supports inserting non-negative integers and querying maximum XOR.
type BinaryTrie struct {
	root   *BinaryTrieNode
	maxBit int
}

// NewBinaryTrie creates an empty BinaryTrie with the default 30-bit width.
func NewBinaryTrie() *BinaryTrie {
	return NewBinaryTrieWithBits(defaultBinaryTrieBitWidth)
}

// NewBinaryTrieWithBits creates a BinaryTrie supporting numbers up to (1 << (maxBit + 1)) - 1.
func NewBinaryTrieWithBits(maxBit int) *BinaryTrie {
	return &BinaryTrie{
		root:   &BinaryTrieNode{},
		maxBit: maxBit,
	}
}

// Insert inserts a non-negative integer into the binary trie.
func (trie *BinaryTrie) Insert(val int) {
	currNode := trie.root
	for bitIndex := trie.maxBit; bitIndex >= 0; bitIndex-- {
		bit := (val >> bitIndex) & 1
		// 若該位元分支節點尚未建立，則動態配置新節點
		if currNode.children[bit] == nil {
			currNode.children[bit] = &BinaryTrieNode{}
		}
		currNode = currNode.children[bit]
	}
}

// QueryMaxXOR finds the maximum (candidate ^ val) for any candidate in the trie.
func (trie *BinaryTrie) QueryMaxXOR(val int) int {
	currNode := trie.root
	maxXOR := 0

	for bitIndex := trie.maxBit; bitIndex >= 0; bitIndex-- {
		bit := (val >> bitIndex) & 1
		targetBit := 1 - bit

		// 優先走相反位元分支（targetBit），以便在該位元產生 XOR 為 1 的最大值
		if currNode.children[targetBit] != nil {
			maxXOR |= (1 << bitIndex)
			currNode = currNode.children[targetBit]
			// 若無法走相反位元，則退而求其次走相同位元分支（該位元 XOR 為 0）
		} else if currNode.children[bit] != nil {
			currNode = currNode.children[bit]
			// Trie 為空或無可用路徑時提前終止
		} else {
			break
		}
	}

	return maxXOR
}
