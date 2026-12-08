package main

import (
	ds "coding/pkg/data_structure/heap"
	"sort"
)

// investmentProject 封裝單一專案之純利潤與啟動最低資本門檻
type investmentProject struct {
	profit             int
	capitalRequirement int
}

// ProjectPool [Project Capital Pool] 管理專案排序、門檻解鎖與利潤堆積
type ProjectPool struct {
	projects      []investmentProject
	projectCursor int
	profitHeap    *ds.MaxHeap[int]
}

// NewProjectPool [Capital Order Sorting] 建立並依資本門檻升序排序專案池
func NewProjectPool(projectProfits []int, projectCapitals []int) *ProjectPool {
	projectCount := len(projectProfits)
	projects := make([]investmentProject, projectCount)
	for index := 0; index < projectCount; index++ {
		projects[index] = investmentProject{
			profit:             projectProfits[index],
			capitalRequirement: projectCapitals[index],
		}
	}

	sort.Slice(projects, func(indexA, indexB int) bool {
		return projects[indexA].capitalRequirement < projects[indexB].capitalRequirement
	})

	return &ProjectPool{
		projects:      projects,
		projectCursor: 0,
		profitHeap:    ds.NewMaxHeap[int](),
	}
}

// UnlockAffordable [Capital Threshold Unlocking] 將所有需求資本小於等於 currentCapital 的專案利潤推入 MaxHeap
func (pool *ProjectPool) UnlockAffordable(currentCapital int) {
	totalProjects := len(pool.projects)
	for pool.projectCursor < totalProjects && pool.projects[pool.projectCursor].capitalRequirement <= currentCapital {
		pool.profitHeap.Push(pool.projects[pool.projectCursor].profit)
		pool.projectCursor++
	}
}

// HasAvailableProject [Greedy Profit Max-Heap] 檢查當前是否有已解鎖且可執行的專案
func (pool *ProjectPool) HasAvailableProject() bool {
	return pool.profitHeap.Len() > 0
}

// PopMaxProfit [Greedy Profit Max-Heap] 從已解鎖專案中取出最大純利潤
func (pool *ProjectPool) PopMaxProfit() int {
	return pool.profitHeap.Pop()
}
