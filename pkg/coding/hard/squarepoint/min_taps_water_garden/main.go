package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates all three approaches on Min Taps (LC-1326).
func Example_integration() {
	cases := []struct {
		name         string
		gardenLength int
		ranges       []int
	}{
		{name: "single tap covers all", gardenLength: 5, ranges: []int{3, 4, 1, 1, 0, 0}},
		{name: "all zero ranges", gardenLength: 3, ranges: []int{0, 0, 0, 0}},
		{name: "multiple taps chaining", gardenLength: 7, ranges: []int{1, 2, 1, 0, 2, 1, 0, 1}},
		{name: "gap in middle unreachable", gardenLength: 8, ranges: []int{1, 0, 0, 0, 0, 0, 0, 0, 1}},
		{name: "exact cover adjacent taps", gardenLength: 4, ranges: []int{1, 0, 1, 0, 1}},
		{name: "single unit garden", gardenLength: 1, ranges: []int{1, 0}},
	}

	for _, tc := range cases {
		fmt.Printf("%s (Greedy / DP / SortGreedy): %d %d %d\n",
			tc.name,
			MinTapsGreedy(tc.gardenLength, tc.ranges),
			MinTapsDP(tc.gardenLength, tc.ranges),
			MinTapsSortGreedy(tc.gardenLength, tc.ranges),
		)
	}

	// Output:
	// single tap covers all (Greedy / DP / SortGreedy): 1 1 1
	// all zero ranges (Greedy / DP / SortGreedy): -1 -1 -1
	// multiple taps chaining (Greedy / DP / SortGreedy): 3 3 3
	// gap in middle unreachable (Greedy / DP / SortGreedy): -1 -1 -1
	// exact cover adjacent taps (Greedy / DP / SortGreedy): 3 3 3
	// single unit garden (Greedy / DP / SortGreedy): 1 1 1
}
