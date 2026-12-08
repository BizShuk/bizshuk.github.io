package main

// DiscreteBinarySearchPartitioner [Discrete Binary Search Threshold] solves the minimax latency problem by binary searching over unique edge latencies.
type DiscreteBinarySearchPartitioner struct {
	graph *RegionPartitioner
}

// NewDiscreteBinarySearchPartitioner constructs a DiscreteBinarySearchPartitioner instance.
func NewDiscreteBinarySearchPartitioner(nodeCount int, rawEdges [][]int) *DiscreteBinarySearchPartitioner {
	return &DiscreteBinarySearchPartitioner{
		graph: NewRegionPartitioner(nodeCount, rawEdges),
	}
}

// Solve [Discrete Binary Search Threshold] determines the minimum possible maximum latency via binary search over unique sorted edge latencies.
func (solver *DiscreteBinarySearchPartitioner) Solve(maxRegions int) int {
	nodeCount := solver.graph.NodeCount()
	if nodeCount <= maxRegions {
		return 0
	}

	// [Unique Latency Extraction] Deduplicate edge latencies (and include baseline 0) to shrink the discrete binary search space.
	// If duplicate latencies were kept, correctness would still hold because the feasibility predicate
	// (CountComponentsWithLatencyCap <= maxRegions) is monotonic, but redundant DSU checks would be executed
	// for identical threshold values.
	uniqueLatencies := solver.graph.UniqueLatencies()
	highestLatency := uniqueLatencies[len(uniqueLatencies)-1]
	if solver.graph.CountComponentsWithLatencyCap(highestLatency) > maxRegions {
		return -1
	}

	// [Binary Search Horizon]
	lowIndex := 0
	highIndex := len(uniqueLatencies) - 1
	optimalLatency := highestLatency

	for lowIndex <= highIndex {
		midIndex := lowIndex + (highIndex-lowIndex)/2
		latencyCandidate := uniqueLatencies[midIndex]

		// [DSU Threshold Connectivity]
		if solver.graph.CountComponentsWithLatencyCap(latencyCandidate) <= maxRegions {
			optimalLatency = latencyCandidate
			highIndex = midIndex - 1
		} else {
			lowIndex = midIndex + 1
		}
	}

	return optimalLatency
}
