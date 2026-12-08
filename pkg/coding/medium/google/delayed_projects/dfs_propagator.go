package main

import (
	"slices"

	"coding/pkg/algo/graph"
)

// DFSPropagator [Delay Propagation] traverses downstream dependencies using depth-first search.
type DFSPropagator struct{}

// NewDFSPropagator creates a DFSPropagator.
func NewDFSPropagator() *DFSPropagator {
	return &DFSPropagator{}
}

// Propagate [Delay Propagation] returns all lexicographically sorted projects reachable from initialDelayed.
func (p *DFSPropagator) Propagate(depGraph *graph.Graph[string], initialDelayed []string) []string {
	visited := make(map[string]bool)

	var explore func(currentProject string)
	explore = func(currentProject string) {
		for _, dependentProject := range depGraph.Neighbors(currentProject) {
			if !visited[dependentProject] {
				visited[dependentProject] = true
				explore(dependentProject)
			}
		}
	}

	// [Multi-Source DFS Traversal]
	for _, projectID := range initialDelayed {
		if !visited[projectID] {
			visited[projectID] = true
			explore(projectID)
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
