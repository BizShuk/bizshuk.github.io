package main

import (
	ds "coding/pkg/data_structure/heap"
	"math"
	"sort"
)

// workerProfile 封裝單一工人的能力、薪資期待與單位品質期待比率
type workerProfile struct {
	quality          int
	wage             int
	wageQualityRatio float64
}

// WorkerGroup [Minimum Cost Hiring] 管理工人排序與基於最大堆的滑動品質維護
type WorkerGroup struct {
	workers             []workerProfile
	requiredWorkerCount int
}

// NewWorkerGroup [Ratio Order Sorting] 裝配並按 wageQualityRatio 升序排序所有工人
func NewWorkerGroup(workerQualities []int, workerWages []int, requiredWorkerCount int) *WorkerGroup {
	totalWorkers := len(workerQualities)
	workers := make([]workerProfile, totalWorkers)

	// [Wage-to-Quality Ratio Computation]
	for index := 0; index < totalWorkers; index++ {
		ratio := float64(workerWages[index]) / float64(workerQualities[index])
		workers[index] = workerProfile{
			quality:          workerQualities[index],
			wage:             workerWages[index],
			wageQualityRatio: ratio,
		}
	}

	// [Ratio Order Sorting]
	sort.Slice(workers, func(indexA, indexB int) bool {
		return workers[indexA].wageQualityRatio < workers[indexB].wageQualityRatio
	})

	return &WorkerGroup{
		workers:             workers,
		requiredWorkerCount: requiredWorkerCount,
	}
}

// ComputeMinimumCost [Sliding Quality Max-Heap] 利用最大堆維持 K 個最小品質，滑動尋求最低總薪資
func (group *WorkerGroup) ComputeMinimumCost() float64 {
	qualityHeap := ds.NewMaxHeap[int]()
	currentTotalQuality := 0
	minTotalCost := math.MaxFloat64

	for _, worker := range group.workers {
		// [Sliding Quality Max-Heap] 將當前工人品質推入堆積並累積總和
		qualityHeap.Push(worker.quality)
		currentTotalQuality += worker.quality

		// [Excess Quality Eviction] 若人數超過需求，淘汰品質最高（成本耗費最大）的工人
		if qualityHeap.Len() > group.requiredWorkerCount {
			largestQuality := qualityHeap.Pop()
			currentTotalQuality -= largestQuality
		}

		// [Ratio-Scaled Cost Evaluation] 當團隊人數剛好滿員時，計算以當前 worker 為基準比率的團隊成本
		if qualityHeap.Len() == group.requiredWorkerCount {
			candidateTotalCost := float64(currentTotalQuality) * worker.wageQualityRatio
			if candidateTotalCost < minTotalCost {
				minTotalCost = candidateTotalCost
			}
		}
	}

	return minTotalCost
}
