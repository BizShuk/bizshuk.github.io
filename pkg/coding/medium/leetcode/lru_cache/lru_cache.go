// Package lrucache solves Interview Query "Implement LRU Cache".
package main

import ds "coding/pkg/data_structure/linked_list"

type cacheEntry struct {
	key   string
	value string
}

// LRUCache [LRU Cache] keeps at most capacity items and evicts the least recently used one.
type LRUCache struct {
	capacity int
	index    map[string]*ds.DNode[cacheEntry]
	order    *ds.DoublyLinkedList[cacheEntry]
}

// NewLRUCache returns a cache holding at most capacity items.
func NewLRUCache(capacity int) *LRUCache {
	return &LRUCache{
		capacity: capacity,
		index:    make(map[string]*ds.DNode[cacheEntry], max(capacity, 0)),
		order:    ds.NewDoublyLinkedList[cacheEntry](),
	}
}

// Get [Key Lookup] returns the value for key and marks it used; false means absent.
func (cache *LRUCache) Get(key string) (string, bool) {
	// [Key Lookup]
	targetNode, exists := cache.index[key]
	if !exists {
		return "", false
	}
	// [Recency Ordering]
	cache.order.MoveToFront(targetNode)
	return targetNode.Val.value, true
}

// Set [Capacity-Bounded Update] inserts or updates key and marks it used, evicting the oldest item when full.
func (cache *LRUCache) Set(key, value string) {
	if cache.capacity <= 0 {
		return
	}
	// [Key Lookup & Recency Ordering]
	if existingNode, exists := cache.index[key]; exists {
		existingNode.Val.value = value
		cache.order.MoveToFront(existingNode)
		return
	}
	// [Recency Ordering]
	newNode := &ds.DNode[cacheEntry]{Val: cacheEntry{key: key, value: value}}
	cache.index[key] = newNode
	cache.order.PushFront(newNode)
	// [Capacity Eviction]
	if len(cache.index) > cache.capacity {
		oldest := cache.order.Back()
		cache.order.Remove(oldest)
		delete(cache.index, oldest.Val.key)
	}
}
