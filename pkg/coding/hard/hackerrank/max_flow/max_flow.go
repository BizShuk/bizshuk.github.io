package main

// FlowEdge [Residual Graph Edge] 代表殘量網路（residual graph）中的一條有向邊。
type FlowEdge struct {
	toNode       int
	reverseIndex int // 反向邊在 adj[toNode] 中的索引
	capacity     int
	flow         int
}

// Dinic [Dinic Max Flow] 代表 Dinic 最大流（Max-Flow）演算法的狀態。
type Dinic struct {
	vertexCount int
	adj         [][]FlowEdge
	level       []int
	ptr         []int
}

// NewDinic 初始化 Dinic 求解器，支援 vertexCount 個節點（編號 0 至 vertexCount-1）。
func NewDinic(vertexCount int) *Dinic {
	return &Dinic{
		vertexCount: vertexCount,
		adj:         make([][]FlowEdge, vertexCount),
		level:       make([]int, vertexCount),
		ptr:         make([]int, vertexCount),
	}
}

// AddEdge [Residual Edge Pair] 新增一條從 fromNode 到 toNode 且容量為 capacity 的有向邊。
// 同時會建立一條初始容量為 0 的反向殘量邊。
func (dinic *Dinic) AddEdge(fromNode, toNode, capacity int) {
	forward := FlowEdge{toNode: toNode, reverseIndex: len(dinic.adj[toNode]), capacity: capacity, flow: 0}
	backward := FlowEdge{toNode: fromNode, reverseIndex: len(dinic.adj[fromNode]), capacity: 0, flow: 0}
	dinic.adj[fromNode] = append(dinic.adj[fromNode], forward)
	dinic.adj[toNode] = append(dinic.adj[toNode], backward)
}

// bfs [BFS Level Graph] 依據殘量網路建構分層圖（level graph），計算源點到各節點的最短距離（邊數）。
// 若匯點（sinkNode）可達則回傳 true，否則回傳 false。
func (dinic *Dinic) bfs(sourceNode, sinkNode int) bool {
	for i := range dinic.level {
		dinic.level[i] = -1
	}
	dinic.level[sourceNode] = 0
	queue := []int{sourceNode}

	for len(queue) > 0 {
		currNode := queue[0]
		queue = queue[1:]

		for _, edge := range dinic.adj[currNode] {
			// 若該殘量邊仍有剩餘容量且目標節點尚未被分層（level == -1）
			if edge.capacity-edge.flow > 0 && dinic.level[edge.toNode] == -1 {
				dinic.level[edge.toNode] = dinic.level[currNode] + 1
				queue = append(queue, edge.toNode)
			}
		}
	}

	return dinic.level[sinkNode] != -1
}

// dfs [Blocking Flow DFS] 在分層圖中沿著增廣路徑推送阻塞流（blocking flow）。
// 透過 ptr（當前弧優化）跳過已無殘量或已探訪完畢的死路，回傳本次推送的流量值。
func (dinic *Dinic) dfs(currNode, sinkNode, pushedFlow int) int {
	// 無可推送流量或已抵達匯點時終止遞迴並回傳流量
	if pushedFlow == 0 || currNode == sinkNode {
		return pushedFlow
	}

	for ; dinic.ptr[currNode] < len(dinic.adj[currNode]); dinic.ptr[currNode]++ {
		edgeIndex := dinic.ptr[currNode]
		edge := &dinic.adj[currNode][edgeIndex]
		targetNode := edge.toNode

		// 僅允許沿分層圖下一層（level[to] == level[from] + 1）且剩餘容量大於 0 的邊推送流量
		if dinic.level[targetNode] != dinic.level[currNode]+1 || edge.capacity-edge.flow == 0 {
			continue
		}

		pushable := pushedFlow
		// 若邊的剩餘殘量小於當前可推送流量，以邊的剩餘容量為上限（瓶頸限制）
		if remainingCap := edge.capacity - edge.flow; remainingCap < pushable {
			pushable = remainingCap
		}

		flow := dinic.dfs(targetNode, sinkNode, pushable)
		// 若下游無法推進任何流量，則嘗試下一條出邊
		if flow == 0 {
			continue
		}

		// [Residual Flow Update]
		edge.flow += flow
		dinic.adj[targetNode][edge.reverseIndex].flow -= flow
		return flow
	}

	return 0
}

// MaxFlow [Dinic Max Flow] 計算從 sourceNode 到 sinkNode 的最大流（Maximum Flow）。
func (dinic *Dinic) MaxFlow(sourceNode, sinkNode int) int {
	totalFlow := 0
	// [BFS Level Graph]
	for dinic.bfs(sourceNode, sinkNode) {
		// [Current-Arc Pointer Reset]
		for i := range dinic.ptr {
			dinic.ptr[i] = 0
		}
		// [Blocking Flow DFS]
		for {
			pushed := dinic.dfs(sourceNode, sinkNode, 1<<30)
			// 本輪分層圖中已無任何增廣路徑（阻塞流已滿），結束當前 DFS 階段
			if pushed == 0 {
				break
			}
			totalFlow += pushed
		}
	}
	return totalFlow
}
