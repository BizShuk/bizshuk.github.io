package main

import (
	ds "coding/pkg/data_structure/union_find"
)

// KruskalGreedyPartitioner [Kruskal Bottleneck MST] partitions the network by contracting edges in increasing order of latency using DSU.
type KruskalGreedyPartitioner struct {
	graph *RegionPartitioner
}

// NewKruskalGreedyPartitioner constructs a KruskalGreedyPartitioner instance.
func NewKruskalGreedyPartitioner(nodeCount int, rawEdges [][]int) *KruskalGreedyPartitioner {
	return &KruskalGreedyPartitioner{
		graph: NewRegionPartitioner(nodeCount, rawEdges),
	}
}

// Solve [Kruskal Bottleneck MST] determines the minimum possible maximum latency using Kruskal-style greedy contraction.
func (solver *KruskalGreedyPartitioner) Solve(maxRegions int) int {
	nodeCount := solver.graph.NodeCount()
	if nodeCount <= maxRegions {
		return 0
	}

	// [Ascending Edge Ordering]
	sortedEdges := solver.graph.SortedEdges()
	disjointSet := ds.NewUnionFind(nodeCount)
	disjointSet.InitAll()
	activeRegions := nodeCount

	// [DSU Greedy Contraction]
	for _, edge := range sortedEdges {
		if disjointSet.Union(edge.SourceNode, edge.DestinationNode) {
			activeRegions--
			if activeRegions <= maxRegions {
				return edge.Latency
			}
		}
	}

	if activeRegions > maxRegions {
		return -1
	}

	return 0
}
