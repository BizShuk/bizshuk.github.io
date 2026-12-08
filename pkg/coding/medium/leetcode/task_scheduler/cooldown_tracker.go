package main

// cooldownTask [FIFO Cooldown Queue] 代表正在等待冷卻完成的任務項目
type cooldownTask struct {
	remainingCount int
	readyCycle     int
}

// cooldownTracker [FIFO Cooldown Queue] 透過 FIFO 隊列維護任務冷卻時序
type cooldownTracker struct {
	queue []cooldownTask
}

// newCooldownTracker 建立空白的冷卻管理器
func newCooldownTracker() *cooldownTracker {
	return &cooldownTracker{
		queue: make([]cooldownTask, 0),
	}
}

// Enqueue [FIFO Cooldown Queue] 將執行過但尚未全部完成的任務置入冷卻隊列
func (tracker *cooldownTracker) Enqueue(remainingCount int, readyCycle int) {
	tracker.queue = append(tracker.queue, cooldownTask{
		remainingCount: remainingCount,
		readyCycle:     readyCycle,
	})
}

// PollReady [FIFO Cooldown Queue] 彈出所有在當前時鐘週期 currentCycle 已經冷卻完畢的任務
func (tracker *cooldownTracker) PollReady(currentCycle int) []int {
	readyCounts := make([]int, 0)
	for len(tracker.queue) > 0 && tracker.queue[0].readyCycle <= currentCycle {
		readyCounts = append(readyCounts, tracker.queue[0].remainingCount)
		tracker.queue = tracker.queue[1:]
	}
	return readyCounts
}

// IsEmpty [FIFO Cooldown Queue] 檢查冷卻隊列是否為空
func (tracker *cooldownTracker) IsEmpty() bool {
	return len(tracker.queue) == 0
}
