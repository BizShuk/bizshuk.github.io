package main

// ProjectDelayAnalyzer [Delay Impact Analysis] composes graph construction, cycle detection, and delay propagation.
type ProjectDelayAnalyzer struct {
	graphBuilder  *DependencyGraphBuilder
	cycleDetector *CycleDetector
	propagator    DelayPropagator
}

// NewProjectDelayAnalyzer creates a ProjectDelayAnalyzer with the given DelayPropagator.
func NewProjectDelayAnalyzer(propagator DelayPropagator) *ProjectDelayAnalyzer {
	return &ProjectDelayAnalyzer{
		graphBuilder:  NewDependencyGraphBuilder(),
		cycleDetector: NewCycleDetector(),
		propagator:    propagator,
	}
}

// Analyze [Delay Impact Analysis] finds all delayed projects in lexicographical order or returns ErrCyclicDependency.
func (a *ProjectDelayAnalyzer) Analyze(
	projects []string,
	dependencies [][2]string,
	initialDelayed []string,
) ([]string, error) {
	// [Dependency Graph Construction]
	depGraph := a.graphBuilder.Build(projects, dependencies, initialDelayed)
	// [Cycle Detection]
	if a.cycleDetector.HasCycle(depGraph) {
		return nil, ErrCyclicDependency
	}
	// [Delay Propagation]
	return a.propagator.Propagate(depGraph, initialDelayed), nil
}
