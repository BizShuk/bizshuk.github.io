package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates direct simulation steps.
func Example_integration() {
	simulator := NewRobotSimulator()
	simulator.SimulateCycle("GL")
	fmt.Printf("After 'GL': pos=(%d, %d), dir=%d, bounded=%t\n",
		simulator.positionX, simulator.positionY, simulator.currentDirection, simulator.IsBounded())
	// Output:
	// After 'GL': pos=(0, 1), dir=3, bounded=true
}
