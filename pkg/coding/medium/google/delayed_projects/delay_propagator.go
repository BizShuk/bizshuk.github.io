package main

import (
	"coding/pkg/algo/graph"
)

// DelayPropagator [Delay Propagation] defines a traversal strategy for propagating delays across a DAG.
type DelayPropagator interface {
	Propagate(depGraph *graph.Graph[string], initialDelayed []string) []string
}
