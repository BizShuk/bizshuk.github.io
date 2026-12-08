package main

import (
	"fmt"
)

func main() {
	Example_integration()
}

// Example_integration shows RecursiveInverter and QueueInverter flipping trees.
func Example_integration() {
	sampleValues := []*int{IntPtr(4), IntPtr(2), IntPtr(7), IntPtr(1), IntPtr(3), IntPtr(6), IntPtr(9)}

	rootForRec := TreeFromSlice(sampleValues)
	recursiveInverter := NewRecursiveInverter()
	invertedRec := recursiveInverter.Invert(rootForRec)

	var recResult []int
	for _, valPtr := range TreeToSlice(invertedRec) {
		if valPtr != nil {
			recResult = append(recResult, *valPtr)
		}
	}
	fmt.Printf("RecursiveInverter result: %v\n", recResult)

	rootForQueue := TreeFromSlice(sampleValues)
	queueInverter := NewQueueInverter()
	invertedQueue := queueInverter.Invert(rootForQueue)

	var queueResult []int
	for _, valPtr := range TreeToSlice(invertedQueue) {
		if valPtr != nil {
			queueResult = append(queueResult, *valPtr)
		}
	}
	fmt.Printf("QueueInverter result: %v\n", queueResult)

	// Output:
	// RecursiveInverter result: [4 7 2 9 6 3 1]
	// QueueInverter result: [4 7 2 9 6 3 1]
}
