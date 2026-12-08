package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates building the frequency map and computing the descending intersection.
func Example_integration() {
	intersector := NewMultisetIntersector()
	volcanic := []int{7, 1, 5, 5, 2}
	nonVolcanic := []int{5, 7, 5, 9}
	freq := intersector.BuildFrequencyMap(volcanic)
	fmt.Printf("Count of age 5 in volcanic: %d\n", freq[5])
	fmt.Printf("Intersection descending: %v\n", intersector.IntersectDescending(volcanic, nonVolcanic))
	// Output:
	// Count of age 5 in volcanic: 2
	// Intersection descending: [7 5 5]
}
