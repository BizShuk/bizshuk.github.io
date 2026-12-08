package main

import "fmt"

func main() {
	finder := NewMedianFinder()
	stream := []int{5, 15, 1, 3, 8, 7}
	for _, value := range stream {
		finder.AddNum(value)
		fmt.Printf("Added %d -> median: %.1f\n", value, finder.FindMedian())
	}
}
