package main

import (
	"errors"

	"coding/pkg/algo/graph"
)

// ErrCyclicDependency indicates that a circular dependency exists among projects.
var ErrCyclicDependency = errors.New("circular dependency detected in project graph")

// CycleDetector [Cycle Detection] checks whether a directed dependency graph contains any cycle.
type CycleDetector struct {
	topologicalSorter *graph.KahnTopologicalSort[string]
}

// NewCycleDetector creates a CycleDetector backed by Kahn's topological sort.
func NewCycleDetector() *CycleDetector {
	return &CycleDetector{
		topologicalSorter: graph.NewKahnTopologicalSort[string](),
	}
}

// HasCycle [Cycle Detection] reports whether depGraph contains at least one directed cycle.
func (d *CycleDetector) HasCycle(depGraph *graph.Graph[string]) bool {
	_, isDAG := d.topologicalSorter.Sort(depGraph)
	return !isDAG
}
