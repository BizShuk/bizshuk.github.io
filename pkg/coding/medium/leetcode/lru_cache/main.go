package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration drives the cache through one eviction cycle: the map
// answers lookups, the doubly linked list carries recency, and Set evicts
// whatever sits at the list's back once the index outgrows the capacity.
func Example_integration() {
	cache := NewLRUCache(2)
	cache.Set("user1", "Alex")
	cache.Set("user2", "Brian")
	cache.Set("user3", "Chris") // over capacity: the list's back, user1, is dropped

	fmt.Println(get(cache, "user1"))
	fmt.Println(get(cache, "user2")) // a hit promotes user2 to the front

	cache.Set("user4", "Dana") // user3 is now the back
	fmt.Println(get(cache, "user3"))
	fmt.Println(get(cache, "user2"))
	// Output:
	// user1: "" false
	// user2: "Brian" true
	// user3: "" false
	// user2: "Brian" true
}

func get(cache *LRUCache, key string) string {
	value, exists := cache.Get(key)
	return fmt.Sprintf("%s: %q %v", key, value, exists)
}
