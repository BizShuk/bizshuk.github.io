package main

import (
	"coding/pkg/data_structure/union_find"
	"coding/pkg/data_structure/heap"
	"sort"
)

// RegionPartitionSolver [Minimax Network Partition] defines the strategy contract for solving the minimax component latency problem.
type RegionPartitionSolver interface {
	Solve(maxRegions int) int
}

// NetworkEdge [Network Graph Model] represents a bidirectional link between two regional network nodes with latency.
type NetworkEdge struct {
	SourceNode      int
	DestinationNode int
	Latency         int
}

// GraphNeighbor [Network Graph Model] represents an adjacent node and the connecting link latency.
type GraphNeighbor struct {
	DestinationNode int
	Latency         int
}

// RegionPartitioner [Network Connectivity Engine] manages node partitioning and evaluates regional connectivity boundaries.
type RegionPartitioner struct {
	nodeCount     int
	edges         []NetworkEdge
	adjacencyList [][]GraphNeighbor
}

// NewRegionPartitioner [Adjacency & Edge Construction] constructs a RegionPartitioner instance from raw edge tuples.
func NewRegionPartitioner(nodeCount int, rawEdges [][]int) *RegionPartitioner {
	edgeList := make([]NetworkEdge, 0, len(rawEdges))
	adjacency := make([][]GraphNeighbor, nodeCount)

	for _, rawEdge := range rawEdges {
		if len(rawEdge) >= 3 {
			sourceNode := rawEdge[0]
			destinationNode := rawEdge[1]
			latency := rawEdge[2]

			edgeList = append(edgeList, NetworkEdge{
				SourceNode:      sourceNode,
				DestinationNode: destinationNode,
				Latency:         latency,
			})

			if sourceNode >= 0 && sourceNode < nodeCount && destinationNode >= 0 && destinationNode < nodeCount {
				adjacency[sourceNode] = append(adjacency[sourceNode], GraphNeighbor{
					DestinationNode: destinationNode,
					Latency:         latency,
				})
				adjacency[destinationNode] = append(adjacency[destinationNode], GraphNeighbor{
					DestinationNode: sourceNode,
					Latency:         latency,
				})
			}
		}
	}
	return &RegionPartitioner{
		nodeCount:     nodeCount,
		edges:         edgeList,
		adjacencyList: adjacency,
	}
}

// NodeCount [Network Connectivity Engine] returns the total number of nodes registered in the partitioner.
func (partitioner *RegionPartitioner) NodeCount() int {
	return partitioner.nodeCount
}

// CountComponentsWithLatencyCap [DSU Threshold Connectivity] counts connected regions when only edges with latency <= latencyCap are kept using DSU.
func (partitioner *RegionPartitioner) CountComponentsWithLatencyCap(latencyCap int) int {
	disjointSet := union_find.NewUnionFind(partitioner.nodeCount)
	disjointSet.InitAll()

	for _, edge := range partitioner.edges {
		if edge.Latency <= latencyCap {
			disjointSet.Union(edge.SourceNode, edge.DestinationNode)
		}
	}
	return disjointSet.Sets()
}

// CountComponentsBFS [BFS Threshold Connectivity] counts connected regions when only edges with latency <= latencyCap are kept using BFS traversal.
func (partitioner *RegionPartitioner) CountComponentsBFS(latencyCap int) int {
	visited := make([]bool, partitioner.nodeCount)
	componentCount := 0

	for startNode := 0; startNode < partitioner.nodeCount; startNode++ {
		if !visited[startNode] {
			componentCount++
			visited[startNode] = true
			queue := []int{startNode}

			for len(queue) > 0 {
				currentNode := queue[0]
				queue = queue[1:]

				for _, neighbor := range partitioner.adjacencyList[currentNode] {
					if neighbor.Latency <= latencyCap && !visited[neighbor.DestinationNode] {
						visited[neighbor.DestinationNode] = true
						queue = append(queue, neighbor.DestinationNode)
					}
				}
			}
		}
	}
	return componentCount
}

type primCutCandidate struct {
	destinationNode int
	latency         int
}

// ComputeMinimumSpanningForestEdges [Prim Minimum Spanning Forest] constructs the Minimum Spanning Forest using Prim's algorithm.
// Returns the list of tree edge latencies and the initial count of connected components.
func (partitioner *RegionPartitioner) ComputeMinimumSpanningForestEdges() ([]int, int) {
	visited := make([]bool, partitioner.nodeCount)
	treeEdgeLatencies := make([]int, 0, partitioner.nodeCount)
	initialComponentCount := 0

	for startNode := 0; startNode < partitioner.nodeCount; startNode++ {
		if !visited[startNode] {
			initialComponentCount++
			visited[startNode] = true

			priorityQueue := heap.NewPriorityQueue(func(candidateA, candidateB primCutCandidate) bool {
				return candidateA.latency < candidateB.latency
			})

			for _, neighbor := range partitioner.adjacencyList[startNode] {
				if !visited[neighbor.DestinationNode] {
					priorityQueue.Push(primCutCandidate{
						destinationNode: neighbor.DestinationNode,
						latency:         neighbor.Latency,
					})
				}
			}

			for priorityQueue.Len() > 0 {
				bestEdge := priorityQueue.Pop()
				if visited[bestEdge.destinationNode] {
					continue
				}
				visited[bestEdge.destinationNode] = true
				treeEdgeLatencies = append(treeEdgeLatencies, bestEdge.latency)

				for _, neighbor := range partitioner.adjacencyList[bestEdge.destinationNode] {
					if !visited[neighbor.DestinationNode] {
						priorityQueue.Push(primCutCandidate{
							destinationNode: neighbor.DestinationNode,
							latency:         neighbor.Latency,
						})
					}
				}
			}
		}
	}

	return treeEdgeLatencies, initialComponentCount
}

// UniqueLatencies [Unique Latency Extraction] returns a sorted, deduplicated slice of available edge latencies including zero.
func (partitioner *RegionPartitioner) UniqueLatencies() []int {
	latencySet := make(map[int]struct{})
	latencySet[0] = struct{}{}
	for _, edge := range partitioner.edges {
		latencySet[edge.Latency] = struct{}{}
	}

	uniqueValues := make([]int, 0, len(latencySet))
	for latency := range latencySet {
		uniqueValues = append(uniqueValues, latency)
	}
	sort.Ints(uniqueValues)
	return uniqueValues
}

// SortedEdges [Ascending Edge Ordering] returns a copy of network edges sorted in ascending order of latency.
func (partitioner *RegionPartitioner) SortedEdges() []NetworkEdge {
	sortedCopy := make([]NetworkEdge, len(partitioner.edges))
	copy(sortedCopy, partitioner.edges)
	sort.Slice(sortedCopy, func(firstIndex, secondIndex int) bool {
		return sortedCopy[firstIndex].Latency < sortedCopy[secondIndex].Latency
	})
	return sortedCopy
}

// MaximumLatency [Maximum Latency Bound] returns the largest latency among all registered edges.
func (partitioner *RegionPartitioner) MaximumLatency() int {
	maxLatency := 0
	for _, edge := range partitioner.edges {
		if edge.Latency > maxLatency {
			maxLatency = edge.Latency
		}
	}
	return maxLatency
}
