package main

// BinarySearchBFSPartitioner [Binary Search BFS Threshold] solves the minimax latency problem using binary search over latency with BFS traversal.
type BinarySearchBFSPartitioner struct {
	graph *RegionPartitioner
}

// NewBinarySearchBFSPartitioner constructs a BinarySearchBFSPartitioner instance.
func NewBinarySearchBFSPartitioner(nodeCount int, rawEdges [][]int) *BinarySearchBFSPartitioner {
	return &BinarySearchBFSPartitioner{
		graph: NewRegionPartitioner(nodeCount, rawEdges),
	}
}

// Solve [Binary Search BFS Threshold] determines the minimum possible maximum latency via binary search on continuous latency using BFS graph traversal.
func (solver *BinarySearchBFSPartitioner) Solve(maxRegions int) int {
	nodeCount := solver.graph.NodeCount()
	if nodeCount <= maxRegions {
		return 0
	}

	// [Maximum Latency Bound]
	highestLatency := solver.graph.MaximumLatency()
	if solver.graph.CountComponentsBFS(highestLatency) > maxRegions {
		return -1
	}

	// [Binary Search Horizon]
	lowBound := 0
	highBound := highestLatency
	optimalLatency := highestLatency

	for lowBound <= highBound {
		midLatency := lowBound + (highBound-lowBound)/2
		// [BFS Threshold Connectivity]
		if solver.graph.CountComponentsBFS(midLatency) <= maxRegions {
			optimalLatency = midLatency
			highBound = midLatency - 1
		} else {
			lowBound = midLatency + 1
		}
	}

	return optimalLatency
}
