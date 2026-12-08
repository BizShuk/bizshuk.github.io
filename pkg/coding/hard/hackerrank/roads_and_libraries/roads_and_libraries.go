package main

// RoadsAndLibraries [Connected Components Cost Optimization] determines the minimum cost to provide library access to all cities.
// cityCount is the number of cities (1-indexed).
// costLib is the cost to build a library.
// costRoad is the cost to repair a road.
// roadPairs is a list of pairs [cityA, cityB] representing available roads.
func RoadsAndLibraries(cityCount int, costLib int, costRoad int, roadPairs [][]int) int64 {
	// [Library Cost Short-Circuit] If building a library is cheaper or equal to repairing a road,
	// build a library in every city.
	if int64(costLib) <= int64(costRoad) {
		return int64(cityCount) * int64(costLib)
	}

	// [Adjacency List Construction] Build adjacency list
	adj := make([][]int, cityCount+1)
	for _, edge := range roadPairs {
		cityA, cityB := edge[0], edge[1]
		adj[cityA] = append(adj[cityA], cityB)
		adj[cityB] = append(adj[cityB], cityA)
	}

	visited := make([]bool, cityCount+1)
	var totalCost int64 = 0

	// [BFS Connected Component Traversal] Traverse each connected component
	for startCity := 1; startCity <= cityCount; startCity++ {
		if !visited[startCity] {
			componentSize := 0
			// Queue for BFS
			queue := []int{startCity}
			visited[startCity] = true

			for len(queue) > 0 {
				currCity := queue[0]
				queue = queue[1:]
				componentSize++

				for _, neighbor := range adj[currCity] {
					if !visited[neighbor] {
						visited[neighbor] = true
						queue = append(queue, neighbor)
					}
				}
			}

			// [Spanning Tree Cost Calculation] Cost for this component: 1 library + (size - 1) roads
			componentCost := int64(costLib) + int64(componentSize-1)*int64(costRoad)
			totalCost += componentCost
		}
	}

	return totalCost
}
