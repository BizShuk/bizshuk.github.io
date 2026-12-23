package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates 2D and 1D DP on Distinct Subsequences (LC-115).
func Example_integration() {
	fmt.Println("rabbbit / rabbit:", NumDistinct2D("rabbbit", "rabbit"), NumDistinct1D("rabbbit", "rabbit"))
	fmt.Println("rbabbbit / rabbit:", NumDistinct2D("rbabbbit", "rabbit"), NumDistinct1D("rbabbbit", "rabbit"))
	fmt.Println("rbabbrabb / rab:", NumDistinct2D("rbabbrabb", "rab"), NumDistinct1D("rbabbrabb", "rab"))
	fmt.Println("babgbag / bag:", NumDistinct2D("babgbag", "bag"), NumDistinct1D("babgbag", "bag"))

	// Output:
	// rabbbit / rabbit: 3 3
	// rbabbbit / rabbit: 3 3
	// rbabbrabb / rab: 8 8
	// babgbag / bag: 5 5
}
