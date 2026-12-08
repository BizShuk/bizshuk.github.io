package quest

// MinTime calculates the minimum time to process all requests using binary search on answer.
func (sp *ServerProcess) MinTime() int {
	totalRequests := len(sp.requests)
	if totalRequests == 0 {
		return 0
	}

	canComplete := func(limit int) bool {
		var extraCapacity int64
		var excessRequests int64

		for _, count := range sp.serverFrequency {
			if count > limit {
				excessRequests += int64(count - limit)
			} else {
				extraCapacity += int64((limit - count) / 2)
			}
		}

		return extraCapacity >= excessRequests
	}

	low := 1
	high := totalRequests // 全部留在專屬伺服器時最大負載 <= M，故 M 必定可行
	best := high

	for low <= high {
		mid := low + (high-low)/2
		if canComplete(mid) {
			best = mid
			high = mid - 1
		} else {
			low = mid + 1
		}
	}

	return best
}
