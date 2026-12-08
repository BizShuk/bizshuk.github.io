package main

import (
	ds "coding/pkg/data_structure/heap"
)

// StoneSmasher [Max-Heap Simulation] 封裝石頭對撞粉碎過程之狀態機
type StoneSmasher struct {
	stoneHeap *ds.MaxHeap[int]
}

// NewStoneSmasher [Max-Heap Construction] 初始化對撞模擬器，將所有石頭放入最大堆
func NewStoneSmasher(stoneWeights []int) *StoneSmasher {
	maxHeap := ds.NewMaxHeap[int]()
	for _, weight := range stoneWeights {
		maxHeap.Push(weight)
	}
	return &StoneSmasher{
		stoneHeap: maxHeap,
	}
}

// SmashStep [Pairwise Stone Smash] 執行單步粉碎操作，回傳碰撞兩者質量、剩餘質量與是否完全銷毀
func (smasher *StoneSmasher) SmashStep() (firstWeight int, secondWeight int, remainingWeight int, destroyed bool) {
	if smasher.stoneHeap.Len() < 2 {
		return 0, 0, 0, false
	}

	// [Heaviest Pair Extraction]
	firstWeight = smasher.stoneHeap.Pop()
	secondWeight = smasher.stoneHeap.Pop()

	if firstWeight == secondWeight {
		return firstWeight, secondWeight, 0, true
	}

	// [Remainder Re-insertion]
	remainingWeight = firstWeight - secondWeight
	smasher.stoneHeap.Push(remainingWeight)
	return firstWeight, secondWeight, remainingWeight, false
}

// Simulate [Max-Heap Simulation] 執行對撞直至最多剩餘一顆石頭，回傳其質量（無剩餘則回傳 0）
func (smasher *StoneSmasher) Simulate() int {
	// [Pairwise Stone Smash]
	for smasher.stoneHeap.Len() > 1 {
		smasher.SmashStep()
	}

	// [Final Stone Extraction]
	if smasher.stoneHeap.Len() == 1 {
		return smasher.stoneHeap.Pop()
	}

	return 0
}

// RemainingCount 回傳當前堆中剩餘石頭數量
func (smasher *StoneSmasher) RemainingCount() int {
	return smasher.stoneHeap.Len()
}
