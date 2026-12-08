package main

import (
	"fmt"
	"os"
)

func main() {
	Example_integration()
}

// Example_integration demonstrates buffering FizzBuzz numbers into memory
// and flushing to standard output in a single write call.
func Example_integration() {
	upperLimit := 15
	bufferedFormatter := NewFizzBuzzBuffer(upperLimit)
	bufferedFormatter.PopulateRange(upperLimit)

	fmt.Print("Buffered Output:\n")
	_, writeError := bufferedFormatter.FlushTo(os.Stdout)
	if writeError != nil {
		fmt.Printf("Flush error: %v\n", writeError)
	}

	// Output:
	// Buffered Output:
	// 1
	// 2
	// Fizz
	// 4
	// Buzz
	// Fizz
	// 7
	// 8
	// Fizz
	// Buzz
	// 11
	// Fizz
	// 13
	// 14
	// FizzBuzz
}
