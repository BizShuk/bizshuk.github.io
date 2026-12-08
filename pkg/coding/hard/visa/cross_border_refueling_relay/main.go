package main

import "fmt"

func main() {
	target := 100
	startFuel := 10
	stations := [][]int{
		{10, 60},
		{20, 30},
		{30, 30},
		{60, 40},
	}
	result := MinRefuelingRelays(target, startFuel, stations)
	fmt.Printf("Minimum Refueling Relays required: %d\n", result)
}
