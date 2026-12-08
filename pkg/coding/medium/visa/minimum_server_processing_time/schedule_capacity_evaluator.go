package main

// ScheduleCapacityEvaluator [Capacity Feasibility Check] evaluates whether a set of server requests can be completed
// within a specified time horizon.
type ScheduleCapacityEvaluator struct {
	serverCount        int
	requestFrequencies []int
	totalRequests      int
}

// NewScheduleCapacityEvaluator [Server Request Aggregation] constructs an evaluator by calculating per-server request frequencies.
func NewScheduleCapacityEvaluator(serverCount int, requests []int) *ScheduleCapacityEvaluator {
	frequencies := make([]int, serverCount+1)
	for _, preferredServerID := range requests {
		if preferredServerID >= 1 && preferredServerID <= serverCount {
			frequencies[preferredServerID]++
		}
	}

	return &ScheduleCapacityEvaluator{
		serverCount:        serverCount,
		requestFrequencies: frequencies,
		totalRequests:      len(requests),
	}
}

// TotalRequests [Server Request Aggregation] returns the total count of processed requests.
func (evaluator *ScheduleCapacityEvaluator) TotalRequests() int {
	return evaluator.totalRequests
}

// CanCompleteWithinHorizon [Capacity Feasibility Check] determines whether all requests can be executed concurrently
// across all servers within the given timeHorizon.
//
// Rules:
// - A server executing its natively assigned request consumes 1 unit of time.
// - A server executing a non-native request offloaded from another server consumes 2 units of time.
// - Servers operate concurrently and can only process one request at any given time unit.
func (evaluator *ScheduleCapacityEvaluator) CanCompleteWithinHorizon(timeHorizon int) bool {
	if timeHorizon <= 0 {
		return evaluator.totalRequests == 0
	}

	var totalExcessRequests int64
	var totalSpareCapacity int64

	// [Overload Excess vs Spare Capacity]
	for serverID := 1; serverID <= evaluator.serverCount; serverID++ {
		assignedCount := evaluator.requestFrequencies[serverID]

		if assignedCount > timeHorizon {
			// This server cannot complete all its native requests within timeHorizon.
			// The remaining requests must be offloaded to other servers.
			totalExcessRequests += int64(assignedCount - timeHorizon)
		} else {
			// This server finishes all native requests in assignedCount time units.
			// Its remaining idle time can be utilized to process foreign requests (2 units each).
			idleTimeRemaining := timeHorizon - assignedCount
			totalSpareCapacity += int64(idleTimeRemaining / 2)
		}
	}

	// Because servers with spare capacity are distinct from servers with excess requests,
	// any spare slot can legally process any excess foreign request without collision.
	return totalExcessRequests <= totalSpareCapacity
}
