package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration fills hour and minute digits separately and resolves with EnumeratingResolver.
func Example_integration() {
	clockDigits := [5]byte{'2', '?', ':', '?', '0'}

	NewHourFiller().Fill(&clockDigits)
	fmt.Printf("after HourFiller: %s\n", string(clockDigits[:]))

	NewMinuteFiller().Fill(&clockDigits)
	fmt.Printf("after MinuteFiller: %s\n", string(clockDigits[:]))

	fmt.Printf("Enumerating ?4:??: %s\n", NewEnumeratingResolver().Resolve("?4:??"))

	// Output:
	// after HourFiller: 23:?0
	// after MinuteFiller: 23:50
	// Enumerating ?4:??: 14:59
}
