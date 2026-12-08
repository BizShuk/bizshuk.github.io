package main

// BinarySearchDSUPartitioner [Binary Search DSU Threshold] solves the minimax latency problem using binary search over latency with DSU.
type BinarySearchDSUPartitioner struct {
	graph *RegionPartitioner
}

// NewBinarySearchDSUPartitioner constructs a BinarySearchDSUPartitioner instance.
func NewBinarySearchDSUPartitioner(nodeCount int, rawEdges [][]int) *BinarySearchDSUPartitioner {
	return &BinarySearchDSUPartitioner{
		graph: NewRegionPartitioner(nodeCount, rawEdges),
	}
}

// Solve [Binary Search DSU Threshold] determines the minimum possible maximum latency via binary search on continuous latency using DSU.
func (solver *BinarySearchDSUPartitioner) Solve(maxRegions int) int {
	nodeCount := solver.graph.NodeCount()
	if nodeCount <= maxRegions {
		return 0
	}

	// [Maximum Latency Bound]
	highestLatency := solver.graph.MaximumLatency()
	if solver.graph.CountComponentsWithLatencyCap(highestLatency) > maxRegions {
		return -1
	}

	// [Binary Search Horizon] Binary search over continuous integer latency range [0, highestLatency].
	// Although midLatency is computed as (low + high) / 2 and might not directly equal an edge latency,
	// the feasibility predicate (CountComponentsWithLatencyCap <= maxRegions) is a step function that only
	// changes boolean value at exact edge weights. The lower-bound binary search naturally converges to the
	// exact minimal integer threshold where the predicate becomes true, which is an actual edge latency (or 0).
	lowBound := 0
	highBound := highestLatency
	optimalLatency := highestLatency

	for lowBound <= highBound {
		midLatency := lowBound + (highBound-lowBound)/2
		// [DSU Threshold Connectivity]
		if solver.graph.CountComponentsWithLatencyCap(midLatency) <= maxRegions {
			optimalLatency = midLatency
			highBound = midLatency - 1
		} else {
			lowBound = midLatency + 1
		}
	}

	return optimalLatency
}
