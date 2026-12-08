package main

import (
	ds "coding/pkg/data_structure/heap"
)

// TaskScheduler [Greedy Frequency Scheduling] 負責驅動最大堆與冷卻佇列之任務調度
type TaskScheduler struct {
	maxHeap          *ds.MaxHeap[int]
	cooldown         *cooldownTracker
	cooldownInterval int
}

// NewTaskScheduler [Task Frequency Counting] 統計任務頻次並初始化調度器
func NewTaskScheduler(tasks []byte, cooldownInterval int) *TaskScheduler {
	// [Frequency Aggregation]
	frequencyMap := make(map[byte]int)
	for _, task := range tasks {
		frequencyMap[task]++
	}

	// [Max-Heap Initialization]
	maxHeap := ds.NewMaxHeap[int]()
	for _, count := range frequencyMap {
		maxHeap.Push(count)
	}

	return &TaskScheduler{
		maxHeap:          maxHeap,
		cooldown:         newCooldownTracker(),
		cooldownInterval: cooldownInterval,
	}
}

// Schedule [Greedy Frequency Scheduling] 模擬時鐘推進並回傳完成所有任務所需的總時鐘週期
func (scheduler *TaskScheduler) Schedule() int {
	currentCycle := 0

	for scheduler.maxHeap.Len() > 0 || !scheduler.cooldown.IsEmpty() {
		// [FIFO Cooldown Queue] 1. 將冷卻期滿的任務重新推回 MaxHeap
		readyTasks := scheduler.cooldown.PollReady(currentCycle)
		for _, count := range readyTasks {
			scheduler.maxHeap.Push(count)
		}

		// [Greedy Max-Frequency Dispatch] 2. 決策執行：若有任務可用則執行頻次最高者，否則閒置 (IDLE)
		if scheduler.maxHeap.Len() > 0 {
			remainingCount := scheduler.maxHeap.Pop() - 1
			if remainingCount > 0 {
				unlockCycle := currentCycle + scheduler.cooldownInterval + 1
				scheduler.cooldown.Enqueue(remainingCount, unlockCycle)
			}
		}

		// 推進時鐘週期
		currentCycle++
	}

	return currentCycle
}
