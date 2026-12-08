package main

import (
	"fmt"
)

func main() {
	Example_integration()
}

// Example_integration 展示 TaskScheduler 協同 MaxHeap 與冷卻隊列之模擬成果
func Example_integration() {
	tasks := []byte{'A', 'A', 'A', 'B', 'B', 'B'}
	scheduler := NewTaskScheduler(tasks, 2)
	totalCycles := scheduler.Schedule()
	fmt.Printf("Tasks: %s, Cooldown: 2 -> Total Cycles: %d\n", string(tasks), totalCycles)

	// Output:
	// Tasks: AAABBB, Cooldown: 2 -> Total Cycles: 8
}
