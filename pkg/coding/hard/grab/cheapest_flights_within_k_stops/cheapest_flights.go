package main

import "math"

// FindCheapestPrice returns the minimum cost from src to dst using at most maxStops stops.
func FindCheapestPrice(numCities int, flights [][]int, src, dst, maxStops int) int {
	const infinity = math.MaxInt32
	dist := make([]int, numCities)
	for city := range dist {
		dist[city] = infinity
	}
	dist[src] = 0

	for step := 0; step <= maxStops; step++ {
		nextDist := make([]int, numCities)
		copy(nextDist, dist)
		for _, flight := range flights {
			fromCity, toCity, price := flight[0], flight[1], flight[2]
			if dist[fromCity] != infinity && dist[fromCity]+price < nextDist[toCity] {
				nextDist[toCity] = dist[fromCity] + price
			}
		}
		dist = nextDist
	}

	if dist[dst] == infinity {
		return -1
	}
	return dist[dst]
}
