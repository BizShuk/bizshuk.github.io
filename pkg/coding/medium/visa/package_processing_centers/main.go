package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates cycle routing, capacity saturation reset, and tie-breaking.
func Example_integration() {
	capacities := []int{1, 2, 1}
	dailyLog := []string{
		"PACKAGE",
		"PACKAGE",
		"PACKAGE",
		"PACKAGE",
		"CLOSURE 0",
		"PACKAGE",
	}

	router := NewCycleRouter(capacities)
	for eventIndex, eventLog := range dailyLog {
		dispatched := router.ProcessEvent(eventLog)
		fmt.Printf("Event %d (%s) -> Handled: %t, CurrentPointer: %d\n",
			eventIndex+1, eventLog, dispatched, router.currentPointer)
	}

	// Output:
	// Event 1 (PACKAGE) -> Handled: true, CurrentPointer: 1
	// Event 2 (PACKAGE) -> Handled: true, CurrentPointer: 2
	// Event 3 (PACKAGE) -> Handled: true, CurrentPointer: 0
	// Event 4 (PACKAGE) -> Handled: true, CurrentPointer: 2
	// Event 5 (CLOSURE 0) -> Handled: true, CurrentPointer: 2
	// Event 6 (PACKAGE) -> Handled: true, CurrentPointer: 0
}
