package data_structure

// DNode represents a node in a DoublyLinkedList containing a value of type T.
type DNode[T any] struct {
	Val  T
	prev *DNode[T]
	next *DNode[T]
}

// Prev returns the previous node, or nil if none.
func (node *DNode[T]) Prev() *DNode[T] {
	return node.prev
}

// Next returns the next node, or nil if none.
func (node *DNode[T]) Next() *DNode[T] {
	return node.next
}

// DoublyLinkedList is a circular doubly linked list with a sentinel root node.
type DoublyLinkedList[T any] struct {
	root DNode[T]
	size int
}

// NewDoublyLinkedList creates and initializes an empty DoublyLinkedList.
func NewDoublyLinkedList[T any]() *DoublyLinkedList[T] {
	list := &DoublyLinkedList[T]{}
	list.root.prev = &list.root
	list.root.next = &list.root
	return list
}

// Len returns the number of elements in the list.
func (list *DoublyLinkedList[T]) Len() int {
	return list.size
}

// PushFront inserts node targetNode at the front of the list.
func (list *DoublyLinkedList[T]) PushFront(targetNode *DNode[T]) {
	targetNode.prev = &list.root
	targetNode.next = list.root.next
	list.root.next.prev = targetNode
	list.root.next = targetNode
	list.size++
}

// PushBack inserts node targetNode at the back of the list.
func (list *DoublyLinkedList[T]) PushBack(targetNode *DNode[T]) {
	targetNode.prev = list.root.prev
	targetNode.next = &list.root
	list.root.prev.next = targetNode
	list.root.prev = targetNode
	list.size++
}

// Remove unlinks node targetNode from the list.
func (list *DoublyLinkedList[T]) Remove(targetNode *DNode[T]) {
	// 節點未鏈結在任何串列中時，直接忽略避免空指標異常
	if targetNode.prev == nil || targetNode.next == nil {
		return
	}
	targetNode.prev.next = targetNode.next
	targetNode.next.prev = targetNode.prev
	targetNode.prev = nil
	targetNode.next = nil
	list.size--
}

// MoveToFront moves targetNode to the front of the list.
func (list *DoublyLinkedList[T]) MoveToFront(targetNode *DNode[T]) {
	// 若該節點已在串列開頭，無需重複調整
	if list.root.next == targetNode {
		return
	}
	list.Remove(targetNode)
	list.PushFront(targetNode)
}

// Front returns the first node in the list, or nil if the list is empty.
func (list *DoublyLinkedList[T]) Front() *DNode[T] {
	// 串列為空時回傳 nil
	if list.size == 0 {
		return nil
	}
	return list.root.next
}

// Back returns the last node in the list, or nil if the list is empty.
func (list *DoublyLinkedList[T]) Back() *DNode[T] {
	// 串列為空時回傳 nil
	if list.size == 0 {
		return nil
	}
	return list.root.prev
}
