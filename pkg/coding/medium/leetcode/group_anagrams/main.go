package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration shows the Strategy seam: the Grouper only buckets by
// whatever key a Keyer returns, so swapping SortedKey for CountKey changes the
// signature but not the grouping.
func Example_integration() {
	words := []string{"eat", "tea", "tan", "ate", "nat", "bat"}

	fmt.Println("SortedKey(tea):", NewSortedKey().Key("tea"))

	g := NewGrouper(NewCountKey())
	for _, w := range words {
		g.Add(w)
	}
	fmt.Println("Grouper with CountKey:", g.Groups())
	// Output:
	// SortedKey(tea): aet
	// Grouper with CountKey: [[eat tea ate] [tan nat] [bat]]
}
