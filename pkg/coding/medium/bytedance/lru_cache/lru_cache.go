package main

type cacheNode struct {
	key   int
	value int
	prev  *cacheNode
	next  *cacheNode
}

// LRUCache supports O(1) Get and Put with least-recently-used eviction.
type LRUCache struct {
	capacity  int
	nodeByKey map[int]*cacheNode
	head      *cacheNode
	tail      *cacheNode
}

// NewLRUCache initializes an LRUCache with the given positive capacity.
func NewLRUCache(capacity int) *LRUCache {
	head := &cacheNode{}
	tail := &cacheNode{}
	head.next = tail
	tail.prev = head
	return &LRUCache{
		capacity:  capacity,
		nodeByKey: make(map[int]*cacheNode, capacity),
		head:      head,
		tail:      tail,
	}
}

func (cache *LRUCache) removeNode(node *cacheNode) {
	node.prev.next = node.next
	node.next.prev = node.prev
}

func (cache *LRUCache) insertFront(node *cacheNode) {
	node.next = cache.head.next
	node.prev = cache.head
	cache.head.next.prev = node
	cache.head.next = node
}

// Get returns the value for key if present (marking it most recently used), or -1.
func (cache *LRUCache) Get(key int) int {
	node, exists := cache.nodeByKey[key]
	if !exists {
		return -1
	}
	cache.removeNode(node)
	cache.insertFront(node)
	return node.value
}

// Put inserts or updates key with value, evicting the least recently used entry if over capacity.
func (cache *LRUCache) Put(key, value int) {
	if node, exists := cache.nodeByKey[key]; exists {
		node.value = value
		cache.removeNode(node)
		cache.insertFront(node)
		return
	}

	if len(cache.nodeByKey) == cache.capacity {
		lru := cache.tail.prev
		cache.removeNode(lru)
		delete(cache.nodeByKey, lru.key)
	}

	fresh := &cacheNode{key: key, value: value}
	cache.nodeByKey[key] = fresh
	cache.insertFront(fresh)
}
