package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration replays the scan the entry point performs: Modulus turns
// a prefix sum into a key, EarliestIndex says whether that key was already seen
// far enough back for a subarray of at least two elements.
func Example_integration() {
	nums, divisor := []int{23, 2, 4, 7}, 6

	mod, seen := NewModulus(divisor), NewEarliestIndex()
	sum := 0
	for index, value := range nums {
		sum += value
		key := mod.Key(sum)
		fmt.Printf("i=%d sum=%d key=%d hit=%v\n", index, sum, key, seen.SeenAtLeast(key, index, 2))
	}
	// Output:
	// i=0 sum=23 key=5 hit=false
	// i=1 sum=25 key=1 hit=false
	// i=2 sum=29 key=5 hit=true
	// i=3 sum=36 key=0 hit=true
}
