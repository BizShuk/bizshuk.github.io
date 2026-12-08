package main

import (
	"slices"

	"coding/pkg/algo/graph"
)

// BFSPropagator [Delay Propagation] traverses downstream dependencies using multi-source breadth-first search.
type BFSPropagator struct{}

// NewBFSPropagator creates a BFSPropagator.
func NewBFSPropagator() *BFSPropagator {
	return &BFSPropagator{}
}

// Propagate [Delay Propagation] returns all lexicographically sorted projects reachable from initialDelayed.
func (p *BFSPropagator) Propagate(depGraph *graph.Graph[string], initialDelayed []string) []string {
	visited := make(map[string]bool)
	queue := make([]string, 0, len(initialDelayed))

	// [Multi-Source BFS Initialization]
	for _, projectID := range initialDelayed {
		if !visited[projectID] {
			visited[projectID] = true
			queue = append(queue, projectID)
		}
	}

	// [BFS Reachability Expansion]
	for queueHead := 0; queueHead < len(queue); queueHead++ {
		currentProject := queue[queueHead]
		for _, dependentProject := range depGraph.Neighbors(currentProject) {
			if !visited[dependentProject] {
				visited[dependentProject] = true
				queue = append(queue, dependentProject)
			}
		}
	}

	// [Lexicographical Sorting]
	delayedList := make([]string, 0, len(visited))
	for projectID := range visited {
		delayedList = append(delayedList, projectID)
	}
	slices.Sort(delayedList)
	return delayedList
}
