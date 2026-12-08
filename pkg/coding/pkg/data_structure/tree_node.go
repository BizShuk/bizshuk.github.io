package data_structure

// TreeNode represents a binary tree node with generic value.
type TreeNode[T any] struct {
	Val   T
	Left  *TreeNode[T]
	Right *TreeNode[T]
}

// NewTreeNode creates a new TreeNode with the given value.
func NewTreeNode[T any](val T) *TreeNode[T] {
	return &TreeNode[T]{Val: val}
}

// TreeFromLevelOrder builds a binary tree from a level-order slice where nil represents missing nodes.
// Example: []*int{ptr(1), nil, ptr(2), ptr(3)}
func TreeFromLevelOrder[T any](values []*T) *TreeNode[T] {
	// 輸入為空或根節點為 nil 時，無法構成有效樹結構，回傳 nil
	if len(values) == 0 || values[0] == nil {
		return nil
	}

	root := NewTreeNode(*values[0])
	queue := []*TreeNode[T]{root}
	cursor := 1

	for len(queue) > 0 && cursor < len(values) {
		current := queue[0]
		queue = queue[1:]

		// Left child
		// 檢查是否仍有未處理的子節點資料
		if cursor < len(values) {
			// 若非 nil 則建立左子節點並加入佇列以供後續連接子節點
			if values[cursor] != nil {
				current.Left = NewTreeNode(*values[cursor])
				queue = append(queue, current.Left)
			}
			cursor++
		}

		// Right child
		// 檢查是否仍有未處理的子節點資料
		if cursor < len(values) {
			// 若非 nil 則建立右子節點並加入佇列以供後續連接子節點
			if values[cursor] != nil {
				current.Right = NewTreeNode(*values[cursor])
				queue = append(queue, current.Right)
			}
			cursor++
		}
	}

	return root
}

// ToLevelOrder converts the binary tree into a level-order slice containing nil for empty slots,
// trimming trailing nils.
func (root *TreeNode[T]) ToLevelOrder() []*T {
	// 空樹直接回傳 nil
	if root == nil {
		return nil
	}

	var raw []*T
	queue := []*TreeNode[T]{root}

	for len(queue) > 0 {
		current := queue[0]
		queue = queue[1:]

		// 遇到空插槽加入 nil 作為佔位符並跳過展開子節點
		if current == nil {
			raw = append(raw, nil)
			continue
		}

		valCopy := current.Val
		raw = append(raw, &valCopy)
		queue = append(queue, current.Left)
		queue = append(queue, current.Right)
	}

	// Trim trailing nils
	lastValidIndex := len(raw) - 1
	for lastValidIndex >= 0 && raw[lastValidIndex] == nil {
		lastValidIndex--
	}

	// 若所有節點皆為 nil，回傳 nil
	if lastValidIndex < 0 {
		return nil
	}
	return raw[:lastValidIndex+1]
}
