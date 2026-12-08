package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates direct usage of SpecialKeyboardPlanner.
func Example_integration() {
	planner := NewSpecialKeyboardPlanner()
	fmt.Printf("Planner alone (3 keystrokes): %d\n", planner.ComputeMaxA(3))
	fmt.Printf("Planner alone (7 keystrokes): %d\n", planner.ComputeMaxA(7))
	// Output:
	// Planner alone (3 keystrokes): 3
	// Planner alone (7 keystrokes): 9
}
