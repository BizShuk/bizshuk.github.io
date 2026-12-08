package main

import "fmt"

func main() {
	cache := NewLRUCache(2)
	cache.Put(1, 10)
	cache.Put(2, 20)
	fmt.Println("Get(1):", cache.Get(1))
	cache.Put(3, 30)
	fmt.Println("Get(2) after evict:", cache.Get(2))
	fmt.Println("Get(3):", cache.Get(3))
}
