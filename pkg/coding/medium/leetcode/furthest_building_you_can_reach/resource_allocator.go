package main

import (
	ds "coding/pkg/data_structure/heap"
)

// ResourceAllocator [Greedy Ladder-Brick Swap] 管理梯子與磚塊之混合動態置換
type ResourceAllocator struct {
	ladderClimbs    *ds.MinHeap[int]
	remainingBricks int
	ladderCount     int
}

// NewResourceAllocator 初始化資源分配器
func NewResourceAllocator(brickCount int, ladderCount int) *ResourceAllocator {
	return &ResourceAllocator{
		ladderClimbs:    ds.NewMinHeap[int](),
		remainingBricks: brickCount,
		ladderCount:     ladderCount,
	}
}

// CanAdvance [Greedy Ladder-Brick Swap] 評估是否擁有足夠資源跨越給定落差，並動態調整梯子與磚塊配置
func (allocator *ResourceAllocator) CanAdvance(climbHeight int) bool {
	if climbHeight <= 0 {
		return true
	}

	// [Ladder Assignment] 貪婪假設使用梯子覆蓋該落差
	allocator.ladderClimbs.Push(climbHeight)

	// [Brick Substitution] 若落差數量超過梯子可用額度，將最小落差轉由磚塊承擔
	if allocator.ladderClimbs.Len() > allocator.ladderCount {
		smallestClimb := allocator.ladderClimbs.Pop()
		allocator.remainingBricks -= smallestClimb
	}

	return allocator.remainingBricks >= 0
}

// RemainingBricks [Greedy Ladder-Brick Swap] 查詢剩餘可用磚塊數
func (allocator *ResourceAllocator) RemainingBricks() int {
	return allocator.remainingBricks
}
