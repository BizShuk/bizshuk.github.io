package main

// MinRefuelingRelays [Greedy Refueling Relay] calculates the minimum number of refueling stops required to reach target distance.
// Returns -1 if the target cannot be reached.
func MinRefuelingRelays(target int, startFuel int, stations [][]int) int {
	maxReach := startFuel
	reserveHeap := NewRelayHeap()
	stationIndex := 0
	numStations := len(stations)
	refuelStops := 0

	for maxReach < target {
		// [Reachable Station Enqueue] Enqueue all reachable stations passed so far into the max-heap
		for stationIndex < numStations && stations[stationIndex][0] <= maxReach {
			reserveHeap.Push(stations[stationIndex][1])
			stationIndex++
		}

		// [Unreachable Route Guard] If no reserves available to replenish and target is unreached, route fails
		if reserveHeap.Len() == 0 {
			return -1
		}

		// [Reserve Max-Heap] Greedily consume the largest reserve available
		largestReserve := reserveHeap.Pop()
		maxReach += largestReserve
		refuelStops++
	}

	return refuelStops
}
