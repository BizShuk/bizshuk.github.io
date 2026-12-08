package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates standalone components.
func Example_integration() {
	tokens := []string{"aaa", "bbb", "ccc", "bbb", "aaa", "aaa"}
	frequencyMap := NewWordFrequencyMap().BuildFrequencyMap(tokens)
	fmt.Printf("Frequency map: aaa=%d, bbb=%d, ccc=%d\n", frequencyMap["aaa"], frequencyMap["bbb"], frequencyMap["ccc"])

	selector := NewSecondFrequencySelector()
	fmt.Printf("Selector alone: %s\n", selector.SelectSecondFrequent(frequencyMap))
	// Output:
	// Frequency map: aaa=3, bbb=2, ccc=1
	// Selector alone: bbb
}
