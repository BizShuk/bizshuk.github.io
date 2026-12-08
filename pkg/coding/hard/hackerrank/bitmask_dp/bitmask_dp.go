package main

import (
	"math"
	"math/bits"
)

const infCost = math.MaxInt32 / 2

// TSP [Bitmask DP Hamiltonian Cycle] solves the Traveling Salesperson Problem using Bitmask DP.
// Returns the minimum cost to visit all vertices and return to vertex 0.
// dist is an N x N matrix of positive distances.
func TSP(dist [][]int) int {
	cityCount := len(dist)
	// 城市數量少於等於 1 時，無需旅行或起訖點即為原地，成本為 0
	if cityCount <= 1 {
		return 0
	}

	// [DP State Initialization]
	numStates := 1 << cityCount
	dp := make([][]int, numStates)
	for i := range dp {
		dp[i] = make([]int, cityCount)
		for j := range dp[i] {
			dp[i][j] = infCost
		}
	}

	// Base case: starting at node 0 with mask containing only node 0
	dp[1][0] = 0

	// [Bitmask State Transition]
	for mask := 1; mask < numStates; mask++ {
		// 狀態必須包含出發點城市 0；若未包含則跳過
		if (mask & 1) == 0 {
			continue
		}

		for currCity := 0; currCity < cityCount; currCity++ {
			// 當前城市必須存在於已拜訪集合 mask 中，且該狀態必須為可達（cost < infCost）
			if (mask&(1<<currCity)) == 0 || dp[mask][currCity] >= infCost {
				continue
			}

			// Try transitioning to next unvisited city
			for nextCity := 0; nextCity < cityCount; nextCity++ {
				// 尋找尚未拜訪的城市 nextCity
				if (mask & (1 << nextCity)) == 0 {
					nextMask := mask | (1 << nextCity)
					newCost := dp[mask][currCity] + dist[currCity][nextCity]
					// 若透過 currCity 前往 nextCity 成本更低，鬆弛更新 DP 狀態
					if newCost < dp[nextMask][nextCity] {
						dp[nextMask][nextCity] = newCost
					}
				}
			}
		}
	}

	allVisited := numStates - 1
	minTotalCost := infCost

	// [Cycle Closure] Close the cycle by returning from currCity to 0
	for currCity := 1; currCity < cityCount; currCity++ {
		// 若已拜訪全部城市且抵達 currCity 的狀態可達
		if dp[allVisited][currCity] < infCost {
			total := dp[allVisited][currCity] + dist[currCity][0]
			// 尋找回到城市 0 形成迴路後的最小總成本
			if total < minTotalCost {
				minTotalCost = total
			}
		}
	}

	// 若無法拜訪全部城市並返回起點，回傳 -1
	if minTotalCost >= infCost {
		return -1
	}
	return minTotalCost
}

// MinCostAssignment [Bitmask DP Assignment] finds the minimum cost to assign N workers to N jobs.
// cost[i][j] is the cost of assigning worker i to job j.
func MinCostAssignment(cost [][]int) int {
	workerCount := len(cost)
	// 無工人需指派時成本為 0
	if workerCount == 0 {
		return 0
	}

	// [DP State Initialization]
	numStates := 1 << workerCount
	dp := make([]int, numStates)
	for i := range dp {
		dp[i] = infCost
	}
	dp[0] = 0

	// [Bitmask State Transition]
	for mask := 0; mask < numStates; mask++ {
		// 當前工作指派狀態不可達時跳過
		if dp[mask] >= infCost {
			continue
		}

		// Number of bits set indicates current worker index
		currentWorker := bits.OnesCount(uint(mask))
		// 若所有工人皆已指派工作完畢，跳過
		if currentWorker >= workerCount {
			continue
		}

		for job := 0; job < workerCount; job++ {
			// 尋找尚未被指派的工作 job（mask 的第 job 位元為 0）
			if (mask & (1 << job)) == 0 {
				nextMask := mask | (1 << job)
				val := dp[mask] + cost[currentWorker][job]
				// 若指派該工作給 currentWorker 可獲得更低成本，更新狀態
				if val < dp[nextMask] {
					dp[nextMask] = val
				}
			}
		}
	}

	return dp[numStates-1]
}
