package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates Rover, Plateau, and sequential fleet simulation.
func Example_integration() {
	rover, _ := NewRover(1, 2, 'N')
	rover.TurnLeft()
	fmt.Printf("Rover after TurnLeft: (%d, %d, %c)\n", rover.State().X, rover.State().Y, rover.State().Heading)

	results, _ := SimulateRovers(5, 5, []RoverSpec{
		{StartX: 1, StartY: 2, Heading: 'N', Commands: "LMLMLMLMM"},
		{StartX: 3, StartY: 3, Heading: 'E', Commands: "MMRMMRMRRM"},
	}, IgnoreBlockedMove)
	for idx, state := range results {
		fmt.Printf("Rover %d final: %d %d %c\n", idx+1, state.X, state.Y, state.Heading)
	}
	// Output:
	// Rover after TurnLeft: (1, 2, W)
	// Rover 1 final: 1 3 N
	// Rover 2 final: 5 1 E
}
