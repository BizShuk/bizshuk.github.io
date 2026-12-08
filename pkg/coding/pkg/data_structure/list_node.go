package data_structure

// ListNode represents a singly linked list node with generic value.
type ListNode[T any] struct {
	Val  T
	Next *ListNode[T]
}

// NewListNode creates a new ListNode with the given value.
func NewListNode[T any](val T) *ListNode[T] {
	return &ListNode[T]{Val: val}
}

// ListFromSlice builds a singly linked list from a slice of values.
// Returns nil if values is empty.
func ListFromSlice[T any](values []T) *ListNode[T] {
	// 輸入切片為空時，回傳 nil 代表空鏈結串列
	if len(values) == 0 {
		return nil
	}

	head := &ListNode[T]{Val: values[0]}
	current := head
	for index := 1; index < len(values); index++ {
		current.Next = &ListNode[T]{Val: values[index]}
		current = current.Next
	}
	return head
}

// ToSlice converts a singly linked list starting at node into a slice of values.
func (node *ListNode[T]) ToSlice() []T {
	var result []T
	current := node
	for current != nil {
		result = append(result, current.Val)
		current = current.Next
	}
	return result
}
