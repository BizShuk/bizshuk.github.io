package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates math reduction + two-pointer counting on Number of Perfect Pairs.
func Example_integration() {
	fmt.Println("[0,1,2,3]:", PerfectPairs([]int{0, 1, 2, 3}))
	fmt.Println("[-3,2,-1,4]:", PerfectPairs([]int{-3, 2, -1, 4}))
	fmt.Println("[1,10,100,1000]:", PerfectPairs([]int{1, 10, 100, 1000}))

	// Output:
	// [0,1,2,3]: 2
	// [-3,2,-1,4]: 4
	// [1,10,100,1000]: 0
}
