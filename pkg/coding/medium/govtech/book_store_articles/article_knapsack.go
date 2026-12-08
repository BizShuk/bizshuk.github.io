package main

// ArticleKnapsackPlanner [0-1 Knapsack DP] solves the 0-1 knapsack problem for double-read articles.
type ArticleKnapsackPlanner struct{}

// NewArticleKnapsackPlanner constructs an ArticleKnapsackPlanner.
func NewArticleKnapsackPlanner() *ArticleKnapsackPlanner {
	return &ArticleKnapsackPlanner{}
}

// EffectiveCapacity [Capacity Halving] converts the total daily page limit into single-pass page capacity.
func (p *ArticleKnapsackPlanner) EffectiveCapacity(pageLimit int) int {
	if pageLimit <= 0 {
		return 0
	}
	return pageLimit / 2
}

// MaximizeValue [0-1 Knapsack DP] computes the maximum intellectual value achievable within pageLimit.
func (p *ArticleKnapsackPlanner) MaximizeValue(articlePages []int, intellectualValue []int, pageLimit int) int {
	articleCount := len(articlePages)
	if articleCount == 0 || articleCount != len(intellectualValue) || pageLimit < 0 {
		return 0
	}

	// [Capacity Halving]
	capacity := p.EffectiveCapacity(pageLimit)
	bestValue := make([]int, capacity+1)

	// [0-1 Knapsack DP]
	for i := 0; i < articleCount; i++ {
		pages := articlePages[i]
		value := intellectualValue[i]
		if pages < 0 {
			continue
		}
		for cap := capacity; cap >= pages; cap-- {
			candidate := bestValue[cap-pages] + value
			if candidate > bestValue[cap] {
				bestValue[cap] = candidate
			}
		}
	}

	return bestValue[capacity]
}
