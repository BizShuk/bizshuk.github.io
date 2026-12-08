package quest

import (
	"container/heap"
)

// MinTimeHeap calculates the minimum processing time using greedy heap balancing.
//
// 兩個堆積共用同一份負載狀態 loads：每次轉移後把兩台伺服器的新快照（version 遞增）推入兩個堆積，
// 舊快照在彈出時因 version 落後而被略過，因此最大堆與最小堆永遠描述同一組伺服器負載。
// 每次轉移把最高負載伺服器的 1 個專屬請求（-1）交給最低負載伺服器（+2）。
func (sp *ServerProcess) MinTimeHeap() int {
	if len(sp.serverFrequency) == 0 {
		return 0
	}

	loads := make([]int, len(sp.serverFrequency))
	natives := make([]int, len(sp.serverFrequency))
	copy(loads, sp.serverFrequency)
	copy(natives, sp.serverFrequency)
	versions := make([]int, len(sp.serverFrequency))

	// 同負載時優先選仍有專屬請求可轉出的伺服器
	maxH := &loadHeap{less: func(a, b serverLoad) bool {
		if a.load != b.load {
			return a.load > b.load
		}
		return a.natives > b.natives
	}}
	minH := &loadHeap{less: func(a, b serverLoad) bool { return a.load < b.load }}

	pushSnapshot := func(serverID int) {
		versions[serverID]++
		snapshot := serverLoad{serverID: serverID, version: versions[serverID], load: loads[serverID], natives: natives[serverID]}
		heap.Push(maxH, snapshot)
		heap.Push(minH, snapshot)
	}
	popCurrent := func(h *loadHeap) serverLoad {
		for {
			snapshot := heap.Pop(h).(serverLoad)
			if snapshot.version == versions[snapshot.serverID] {
				return snapshot
			}
		}
	}

	for serverID := range loads {
		pushSnapshot(serverID)
	}

	for {
		busiest := popCurrent(maxH)
		idlest := popCurrent(minH)

		// 差距 <= 2 時轉移無法降低最大值；沒有專屬請求可轉出時也無法再降
		if busiest.load-idlest.load <= 2 || natives[busiest.serverID] == 0 {
			return busiest.load
		}

		loads[busiest.serverID]--
		natives[busiest.serverID]--
		loads[idlest.serverID] += 2
		pushSnapshot(busiest.serverID)
		pushSnapshot(idlest.serverID)
	}
}
