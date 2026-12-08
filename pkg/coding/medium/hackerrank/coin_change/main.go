package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration runs the unbounded knapsack: coins on the outer loop is
// what makes {1,3} and {3,1} one combination rather than two.
func Example_integration() {
	fmt.Println("ways to make 4 from {1,2,3}:", CoinChange(4, []int{1, 2, 3}))
	fmt.Println("ways to make 10 from {2,5,3,6}:", CoinChange(10, []int{2, 5, 3, 6}))
	fmt.Println("amount zero:", CoinChange(0, []int{1, 2, 5}))
	fmt.Println("unreachable amount:", CoinChange(7, []int{4, 6}))
	// Output:
	// ways to make 4 from {1,2,3}: 4
	// ways to make 10 from {2,5,3,6}: 5
	// amount zero: 1
	// unreachable amount: 0
}
