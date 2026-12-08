package main

import (
	"coding/pkg/algo/graph"
)

// DependencyGraphBuilder [Dependency Graph Construction] builds a directed propagation graph where edges point
// from prerequisite projects to their downstream dependent projects.
type DependencyGraphBuilder struct{}

// NewDependencyGraphBuilder creates a DependencyGraphBuilder.
func NewDependencyGraphBuilder() *DependencyGraphBuilder {
	return &DependencyGraphBuilder{}
}

// Build [Dependency Graph Construction] constructs the directed dependency graph from all known projects,
// dependency pairs [dependent, prerequisite], and initial delayed projects.
func (b *DependencyGraphBuilder) Build(
	projects []string,
	dependencies [][2]string,
	initialDelayed []string,
) *graph.Graph[string] {
	depGraph := graph.NewDirectedGraph[string]()

	for _, projectID := range projects {
		depGraph.AddVertex(projectID)
	}
	for _, projectID := range initialDelayed {
		depGraph.AddVertex(projectID)
	}
	for _, depPair := range dependencies {
		dependentProject := depPair[0]
		prerequisiteProject := depPair[1]
		// Delay flows from prerequisite -> dependent.
		depGraph.AddEdge(prerequisiteProject, dependentProject)
	}

	return depGraph
}
