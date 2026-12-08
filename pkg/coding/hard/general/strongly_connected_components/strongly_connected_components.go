package main

// ComponentDAG [Condensed DAG] 代表強連通分量縮點後生成的有向無環圖（DAG）。
type ComponentDAG struct {
	SCCCount   int
	NodeToSCC  []int
	Components [][]int
	AdjList    [][]int
	InDegrees  []int
}

// TaskScheduleResult [Kahn Topological Schedule] 封裝任務排程與關鍵路徑分析之成果。
type TaskScheduleResult struct {
	SCCs          [][]int
	BatchLayers   [][]int
	TotalDuration int
}

// FindSCCsTarjan [Tarjan SCC] 使用 Tarjan's 演算法（DFS）計算有向圖中的所有強連通分量（SCC）。
func FindSCCsTarjan(nodeCount int, edges [][]int) [][]int {
	// [Adjacency List Construction]
	adjList := make([][]int, nodeCount)
	for _, edge := range edges {
		fromNode, toNode := edge[0], edge[1]
		adjList[fromNode] = append(adjList[fromNode], toNode)
	}

	discoveryTime := make([]int, nodeCount)
	lowestReachable := make([]int, nodeCount)
	inStack := make([]bool, nodeCount)
	stack := make([]int, 0, nodeCount)
	timer := 0

	for index := 0; index < nodeCount; index++ {
		discoveryTime[index] = -1
		lowestReachable[index] = -1
	}

	var sccs [][]int
	var dfs func(currNode int)

	// [Tarjan DFS & Lowlink Tracking]
	dfs = func(currNode int) {
		timer++
		discoveryTime[currNode] = timer
		lowestReachable[currNode] = timer
		stack = append(stack, currNode)
		inStack[currNode] = true

		for _, targetNode := range adjList[currNode] {
			if discoveryTime[targetNode] == -1 {
				dfs(targetNode)
				if lowestReachable[targetNode] < lowestReachable[currNode] {
					lowestReachable[currNode] = lowestReachable[targetNode]
				}
			} else if inStack[targetNode] {
				if discoveryTime[targetNode] < lowestReachable[currNode] {
					lowestReachable[currNode] = discoveryTime[targetNode]
				}
			}
		}

		// [SCC Extraction]
		if lowestReachable[currNode] == discoveryTime[currNode] {
			var component []int
			for {
				topNode := stack[len(stack)-1]
				stack = stack[:len(stack)-1]
				inStack[topNode] = false
				component = append(component, topNode)
				if topNode == currNode {
					break
				}
			}
			sccs = append(sccs, component)
		}
	}

	for node := 0; node < nodeCount; node++ {
		if discoveryTime[node] == -1 {
			dfs(node)
		}
	}

	return sccs
}

// BuildCondensedDAG [Condensed DAG] 將強連通分量縮點為超級節點，並構建無環依賴圖。
func BuildCondensedDAG(nodeCount int, edges [][]int, sccs [][]int) *ComponentDAG {
	// [Node-to-SCC Mapping]
	sccCount := len(sccs)
	nodeToSCC := make([]int, nodeCount)
	for sccIndex, component := range sccs {
		for _, node := range component {
			nodeToSCC[node] = sccIndex
		}
	}

	// [Inter-SCC Edge Deduplication]
	adjSet := make([]map[int]struct{}, sccCount)
	for index := 0; index < sccCount; index++ {
		adjSet[index] = make(map[int]struct{})
	}

	for _, edge := range edges {
		fromNode, toNode := edge[0], edge[1]
		fromSCC := nodeToSCC[fromNode]
		toSCC := nodeToSCC[toNode]
		if fromSCC != toSCC {
			adjSet[fromSCC][toSCC] = struct{}{}
		}
	}

	// [DAG Adjacency & In-Degree Counting]
	adjList := make([][]int, sccCount)
	inDegrees := make([]int, sccCount)

	for fromSCC, targets := range adjSet {
		for toSCC := range targets {
			adjList[fromSCC] = append(adjList[fromSCC], toSCC)
			inDegrees[toSCC]++
		}
	}

	return &ComponentDAG{
		SCCCount:   sccCount,
		NodeToSCC:  nodeToSCC,
		Components: sccs,
		AdjList:    adjList,
		InDegrees:  inDegrees,
	}
}

// ScheduleTasksWithCycles [Cycle-Aware Task Scheduling] 結合 Tarjan DFS 縮點與 Kahn's BFS 拓撲排序，完成含環依賴任務的平行排程與工期計算。
func ScheduleTasksWithCycles(taskCount int, dependencies [][]int, taskDurations []int) TaskScheduleResult {
	if taskCount == 0 {
		return TaskScheduleResult{}
	}

	// [Tarjan SCC]
	sccs := FindSCCsTarjan(taskCount, dependencies)
	// [Condensed DAG]
	dag := BuildCondensedDAG(taskCount, dependencies, sccs)

	// [SCC Duration Aggregation]
	sccDurations := make([]int, dag.SCCCount)
	for sccIndex, component := range dag.Components {
		total := 0
		for _, taskID := range component {
			total += taskDurations[taskID]
		}
		sccDurations[sccIndex] = total
	}

	inDegrees := make([]int, dag.SCCCount)
	copy(inDegrees, dag.InDegrees)

	earliestFinish := make([]int, dag.SCCCount)
	queue := make([]int, 0, dag.SCCCount)

	// [Kahn Topological Schedule]
	for sccIndex := 0; sccIndex < dag.SCCCount; sccIndex++ {
		if inDegrees[sccIndex] == 0 {
			queue = append(queue, sccIndex)
			earliestFinish[sccIndex] = sccDurations[sccIndex]
		}
	}

	// [Kahn Topological Schedule]
	var batchLayers [][]int
	for len(queue) > 0 {
		layerSize := len(queue)
		currentLayer := make([]int, 0, layerSize)

		for i := 0; i < layerSize; i++ {
			currSCC := queue[0]
			queue = queue[1:]
			currentLayer = append(currentLayer, currSCC)

			for _, nextSCC := range dag.AdjList[currSCC] {
				finishTime := earliestFinish[currSCC] + sccDurations[nextSCC]
				if finishTime > earliestFinish[nextSCC] {
					earliestFinish[nextSCC] = finishTime
				}

				inDegrees[nextSCC]--
				if inDegrees[nextSCC] == 0 {
					queue = append(queue, nextSCC)
				}
			}
		}
		batchLayers = append(batchLayers, currentLayer)
	}

	// [Critical Path Duration]
	maxDuration := 0
	for _, finish := range earliestFinish {
		if finish > maxDuration {
			maxDuration = finish
		}
	}

	return TaskScheduleResult{
		SCCs:          sccs,
		BatchLayers:   batchLayers,
		TotalDuration: maxDuration,
	}
}
