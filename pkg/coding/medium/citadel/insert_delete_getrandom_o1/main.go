package main

import "fmt"

func main() {
	set := NewRandomizedSet()
	fmt.Println("Insert 10:", set.Insert(10))
	fmt.Println("Insert 20:", set.Insert(20))
	fmt.Println("Insert 10:", set.Insert(10))
	fmt.Println("Remove 10:", set.Remove(10))
	fmt.Println("GetRandom:", set.GetRandom())
}
