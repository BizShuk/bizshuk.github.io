package main

// MinimumServerProcessingTime [Binary Search Horizon] computes the minimum time required to process all requests across
// serverCount servers. Each request takes 1 unit of time on its designated server and 2 units of
// time on any alternative server.
func MinimumServerProcessingTime(serverCount int, requests []int) int {
	if len(requests) == 0 {
		return 0
	}
	if serverCount <= 0 {
		return -1
	}

	// [Server Request Aggregation]
	evaluator := NewScheduleCapacityEvaluator(serverCount, requests)

	// [Binary Search Horizon]
	lowHorizon := 1
	highHorizon := 2 * evaluator.TotalRequests()
	optimalHorizon := highHorizon

	for lowHorizon <= highHorizon {
		candidateHorizon := lowHorizon + (highHorizon-lowHorizon)/2

		// [Capacity Feasibility Check]
		if evaluator.CanCompleteWithinHorizon(candidateHorizon) {
			optimalHorizon = candidateHorizon
			highHorizon = candidateHorizon - 1
		} else {
			lowHorizon = candidateHorizon + 1
		}
	}

	return optimalHorizon
}
