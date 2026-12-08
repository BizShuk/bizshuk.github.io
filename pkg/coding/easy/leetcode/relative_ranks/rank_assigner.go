package main

import (
	ds "coding/pkg/data_structure/heap"
	"strconv"
)

// athleteScore [Indexed Score Pair] 封裝選手的分數與在原始陣列中的索引
type athleteScore struct {
	score         int
	originalIndex int
}

// RankAssigner [Priority-Queue Rank Assignment] 封裝優先隊列排序與名次稱號分配
type RankAssigner struct {
	queue *ds.PriorityQueue[athleteScore]
	count int
}

// NewRankAssigner [Score Priority Queue Construction] 構建名次分配器，並將選手資料載入至最大優先隊列
func NewRankAssigner(scores []int) *RankAssigner {
	less := func(athleteA, athleteB athleteScore) bool {
		return athleteA.score > athleteB.score // 降序排列（最高分優先出隊）
	}

	queue := ds.NewPriorityQueue[athleteScore](less)
	for index, score := range scores {
		queue.Push(athleteScore{
			score:         score,
			originalIndex: index,
		})
	}

	return &RankAssigner{
		queue: queue,
		count: len(scores),
	}
}

// AssignRanks [Priority-Queue Rank Assignment] 依序出隊並依名次填入對應獎牌或位次字串
func (assigner *RankAssigner) AssignRanks() []string {
	ranks := make([]string, assigner.count)
	placement := 1

	for assigner.queue.Len() > 0 {
		currentAthlete := assigner.queue.Pop()
		var rankTitle string

		// [Medal Mapping]
		switch placement {
		case 1:
			rankTitle = "Gold Medal"
		case 2:
			rankTitle = "Silver Medal"
		case 3:
			rankTitle = "Bronze Medal"
		default:
			rankTitle = strconv.Itoa(placement)
		}

		// [Original-Index Placement]
		ranks[currentAthlete.originalIndex] = rankTitle
		placement++
	}

	return ranks
}
