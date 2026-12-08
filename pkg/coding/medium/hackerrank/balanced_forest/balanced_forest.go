package main

import "math"

// BalancedForest [Tree Cut Partitioning] solves the HackerRank Balanced Forest problem.
// nodeValues is the slice of node values (0-indexed, length nodeCount).
// treeEdges is a slice of 2-element slices [nodeA, nodeB] (1-indexed).
// Returns the minimum node weight addedWeight >= 0 to balance the forest into 3 equal trees, or -1 if impossible.
func BalancedForest(nodeValues []int, treeEdges [][]int) int64 {
	nodeCount := len(nodeValues)
	if nodeCount < 3 {
		return -1
	}

	// [Adjacency List Construction]
	adj := make([][]int, nodeCount+1)
	for _, edge := range treeEdges {
		nodeA, nodeB := edge[0], edge[1]
		adj[nodeA] = append(adj[nodeA], nodeB)
		adj[nodeB] = append(adj[nodeB], nodeA)
	}

	valAtNode := make([]int64, nodeCount+1)
	for idx := 0; idx < nodeCount; idx++ {
		valAtNode[idx+1] = int64(nodeValues[idx])
	}

	subtreeSum := make([]int64, nodeCount+1)

	// [Subtree Sum DFS] Step 1: Calculate subtree sums with DFS
	var dfs1 func(currNode, parentNode int) int64
	dfs1 = func(currNode, parentNode int) int64 {
		sum := valAtNode[currNode]
		for _, neighborNode := range adj[currNode] {
			if neighborNode != parentNode {
				sum += dfs1(neighborNode, currNode)
			}
		}
		subtreeSum[currNode] = sum
		return sum
	}

	totalTreeSum := dfs1(1, 0)

	// [Subtree Sum Frequency Maps] Tracking frequencies of subtree sums
	ancestorSums := make(map[int64]int)
	otherSums := make(map[int64]int)

	addFreq := func(freqMap map[int64]int, sumKey int64) {
		freqMap[sumKey]++
	}
	remFreq := func(freqMap map[int64]int, sumKey int64) {
		freqMap[sumKey]--
		if freqMap[sumKey] == 0 {
			delete(freqMap, sumKey)
		}
	}
	hasFreq := func(freqMap map[int64]int, sumKey int64) bool {
		return freqMap[sumKey] > 0
	}

	var minAddedWeight int64 = math.MaxInt64

	// [Candidate Cut Evaluation] Step 2: Traverse tree and check candidate cuts
	var dfs2 func(currNode, parentNode int)
	dfs2 = func(currNode, parentNode int) {
		subSum := subtreeSum[currNode]

		// [Equal-Target Cut Check] Scenario 1: Target sum targetPart = subSum
		if 3*subSum >= totalTreeSum {
			if hasFreq(ancestorSums, 2*subSum) || hasFreq(ancestorSums, totalTreeSum-subSum) || hasFreq(otherSums, subSum) || hasFreq(otherSums, totalTreeSum-2*subSum) {
				diff := 3*subSum - totalTreeSum
				if diff < minAddedWeight {
					minAddedWeight = diff
				}
			}
			// 1 cut: two halves already equal to subSum
			if 2*subSum == totalTreeSum {
				if subSum < minAddedWeight {
					minAddedWeight = subSum
				}
			}
		}

		// [Smaller-Third Cut Check] Scenario 2: Current subtree is the third (smaller) component subSum = totalTreeSum - 2*targetPart
		// So 2*targetPart = totalTreeSum - subSum
		if (totalTreeSum-subSum)%2 == 0 {
			targetPart := (totalTreeSum - subSum) / 2
			if 3*targetPart >= totalTreeSum {
				if hasFreq(ancestorSums, targetPart+subSum) || hasFreq(otherSums, targetPart) {
					diff := 3*targetPart - totalTreeSum
					if diff < minAddedWeight {
						minAddedWeight = diff
					}
				}
			}
		}

		// [Ancestor & Visited Map Maintenance]
		addFreq(ancestorSums, subSum)
		for _, neighborNode := range adj[currNode] {
			if neighborNode != parentNode {
				dfs2(neighborNode, currNode)
			}
		}
		remFreq(ancestorSums, subSum)
		addFreq(otherSums, subSum)
	}

	dfs2(1, 0)

	if minAddedWeight == math.MaxInt64 {
		return -1
	}
	return minAddedWeight
}
