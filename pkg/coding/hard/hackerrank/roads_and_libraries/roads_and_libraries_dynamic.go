package main

// RoadsAndLibrariesDynamic [Connected Components Cost Optimization] determines the minimum cost by dynamically comparing
// the two choices (all libraries vs. 1 library + spanning tree roads) per connected component.
func RoadsAndLibrariesDynamic(cityCount int, costLib int, costRoad int, roadPairs [][]int) int64 {
	// [Adjacency List Construction]
	adj := make([][]int, cityCount+1)
	for _, edge := range roadPairs {
		cityA, cityB := edge[0], edge[1]
		adj[cityA] = append(adj[cityA], cityB)
		adj[cityB] = append(adj[cityB], cityA)
	}

	visited := make([]bool, cityCount+1)
	var totalCost int64 = 0

	// [BFS Connected Component Traversal]
	for startCity := 1; startCity <= cityCount; startCity++ {
		if !visited[startCity] {
			componentSize := 0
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

			// [Per-Component Cost Comparison] Option A: 該連通分量每座城市皆自建圖書館
			costAllLib := int64(componentSize) * int64(costLib)
			// Option B: 該連通分量建 1 座圖書館 + 透過修路連通其餘城市
			costRoadAndOneLib := int64(costLib) + int64(componentSize-1)*int64(costRoad)

			// 動態比較並挑選成本較低者
			if costAllLib < costRoadAndOneLib {
				totalCost += costAllLib
			} else {
				totalCost += costRoadAndOneLib
			}
		}
	}

	return totalCost
}
