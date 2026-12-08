package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration runs sort then sweep by hand: Interval owns the overlap
// test and the extension, the Merger owns the output run, Merge is the adapter
// to the judge's [][]int.
func Example_integration() {
	intervals := []Interval{NewInterval(1, 3), NewInterval(8, 10), NewInterval(2, 6), NewInterval(15, 18)}
	SortByStart(intervals)
	fmt.Println("sorted by start:", intervals)
	fmt.Println("[1,3] overlaps [2,6]:", NewInterval(1, 3).Overlaps(NewInterval(2, 6)))

	merger := NewMerger(len(intervals))
	for _, interval := range intervals {
		merger.Add(interval)
	}
	fmt.Println("Merger result:", merger.Result())
	// Output:
	// sorted by start: [{1 3} {2 6} {8 10} {15 18}]
	// [1,3] overlaps [2,6]: true
	// Merger result: [{1 6} {8 10} {15 18}]
}
