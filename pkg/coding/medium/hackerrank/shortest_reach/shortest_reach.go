package main

import (
	ds "coding/pkg/data_structure/heap"
	"math"
)

// Edge [Graph Representation] represents a directed weighted edge in the graph.
type Edge struct {
	to     int
	weight int
}

// [Priority Queue Entry] Priority Queue item for Dijkstra's algorithm.
type pqItem struct {
	node int
	dist int
}

// ShortestReach [Dijkstra Shortest Path] calculates the shortest distance from starting node startNode to all other nodes.
// Node labels are 1-indexed. Returns slice of distances ordered from 1 to nodeCount, excluding startNode.
// If a node is unreachable, distance is -1.
func ShortestReach(nodeCount int, edges [][]int, startNode int) []int {
	// [Graph Construction & Deduplication] Build adjacency list, collapsing duplicate edges to minimum weight
	adj := make([]map[int]int, nodeCount+1)
	for node := 1; node <= nodeCount; node++ {
		adj[node] = make(map[int]int)
	}

	for _, edge := range edges {
		fromNode, toNode, weight := edge[0], edge[1], edge[2]
		if fromNode == toNode {
			continue // ignore self-loops
		}
		if currWeight, exists := adj[fromNode][toNode]; !exists || weight < currWeight {
			adj[fromNode][toNode] = weight
			adj[toNode][fromNode] = weight
		}
	}

	// [Distance & Heap Initialization]
	dist := make([]int, nodeCount+1)
	for node := 1; node <= nodeCount; node++ {
		dist[node] = math.MaxInt64
	}
	dist[startNode] = 0

	priorityQueue := ds.NewPriorityQueue(func(itemA, itemB pqItem) bool {
		return itemA.dist < itemB.dist
	})
	priorityQueue.Push(pqItem{node: startNode, dist: 0})

	// [Dijkstra Shortest Path]
	for priorityQueue.Len() > 0 {
		top := priorityQueue.Pop()
		currNode := top.node
		currDist := top.dist

		if currDist > dist[currNode] {
			continue
		}

		for neighborNode, weight := range adj[currNode] {
			if dist[currNode]+weight < dist[neighborNode] {
				dist[neighborNode] = dist[currNode] + weight
				priorityQueue.Push(pqItem{node: neighborNode, dist: dist[neighborNode]})
			}
		}
	}

	// [Distance Output Formatting]
	res := make([]int, 0, nodeCount-1)
	for node := 1; node <= nodeCount; node++ {
		if node == startNode {
			continue
		}
		if dist[node] == math.MaxInt64 {
			res = append(res, -1)
		} else {
			res = append(res, dist[node])
		}
	}

	return res
}
