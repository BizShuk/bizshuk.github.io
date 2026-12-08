package main

import (
	"sort"
)

// PrimMSTPartitioner [Prim MSF Heavy-Edge Cut] solves the minimax latency problem top-down by computing the MSF and cutting heavy edges.
type PrimMSTPartitioner struct {
	graph *RegionPartitioner
}

// NewPrimMSTPartitioner constructs a PrimMSTPartitioner instance.
func NewPrimMSTPartitioner(nodeCount int, rawEdges [][]int) *PrimMSTPartitioner {
	return &PrimMSTPartitioner{
		graph: NewRegionPartitioner(nodeCount, rawEdges),
	}
}

// Solve [Prim MSF Heavy-Edge Cut] determines the minimum possible maximum latency via Prim's MSF construction and cutting heaviest edges.
func (solver *PrimMSTPartitioner) Solve(maxRegions int) int {
	nodeCount := solver.graph.NodeCount()
	if nodeCount <= maxRegions {
		return 0
	}

	// [Prim Minimum Spanning Forest]
	treeEdgeLatencies, initialComponentCount := solver.graph.ComputeMinimumSpanningForestEdges()
	if initialComponentCount > maxRegions {
		return -1
	}

	// [Heaviest Edge Pruning]
	sort.Ints(treeEdgeLatencies)

	targetEdgeIndex := nodeCount - maxRegions - 1
	if targetEdgeIndex >= 0 && targetEdgeIndex < len(treeEdgeLatencies) {
		return treeEdgeLatencies[targetEdgeIndex]
	}

	return 0
}
