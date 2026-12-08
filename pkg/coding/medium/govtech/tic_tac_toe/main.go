package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates LineCounters and TicTacToe move replay.
func Example_integration() {
	counters := NewLineCounters(3)
	fmt.Printf("LineCounters won on (0,0): %v\n", counters.RecordMove(0, 0, 1))

	game, _ := NewTicTacToe(3)
	_, _ = game.Move(0, 0, 1)
	_, _ = game.Move(0, 2, 2)
	_, _ = game.Move(1, 1, 1)
	_, _ = game.Move(1, 2, 2)
	status, _ := game.Move(2, 2, 1)
	fmt.Printf("Final TicTacToe status: %s\n", status)
	// Output:
	// LineCounters won on (0,0): false
	// Final TicTacToe status: Player1Won
}
