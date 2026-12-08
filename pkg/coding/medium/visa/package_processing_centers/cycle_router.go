package main

import (
	"strconv"
	"strings"
)

// CycleRouter [Cyclic Package Router] coordinates round-robin package distribution, node failover, and cyclic resets.
type CycleRouter struct {
	centers        []*ProcessingCenter
	currentPointer int
	totalCenters   int
}

// NewCycleRouter [Center Pool Initialization] constructs a cyclic router managing the given initial capacities.
func NewCycleRouter(centerCapacities []int) *CycleRouter {
	centersList := make([]*ProcessingCenter, len(centerCapacities))
	for centerIndex := 0; centerIndex < len(centerCapacities); centerIndex++ {
		centersList[centerIndex] = NewProcessingCenter(centerIndex, centerCapacities[centerIndex])
	}
	return &CycleRouter{
		centers:        centersList,
		currentPointer: 0,
		totalCenters:   len(centerCapacities),
	}
}

// HasOperationalCenters [Operational Availability Check] checks whether any center remains open in the cluster.
func (router *CycleRouter) HasOperationalCenters() bool {
	for _, center := range router.centers {
		if !center.IsClosed {
			return true
		}
	}
	return false
}

// ResetAllOpenCenters [Cluster Capacity Reset] reloads full capacity for all open nodes when a cycle saturates.
func (router *CycleRouter) ResetAllOpenCenters() {
	for _, center := range router.centers {
		center.ResetCapacity()
	}
}

// RoutePackage [Round-Robin Package Routing] dispatches a single incoming package according to round-robin constraints.
func (router *CycleRouter) RoutePackage() bool {
	// [Operational Availability Check]
	if router.totalCenters == 0 || !router.HasOperationalCenters() {
		return false
	}

	// [Round-Robin Scan] First pass: scan one full round from currentPointer
	for attempts := 0; attempts < router.totalCenters; attempts++ {
		targetIndex := (router.currentPointer + attempts) % router.totalCenters
		candidateCenter := router.centers[targetIndex]

		if candidateCenter.CanAccept() {
			candidateCenter.AcceptPackage()
			router.currentPointer = (targetIndex + 1) % router.totalCenters
			return true
		}
	}

	// [Cluster Capacity Reset] If no open center has remaining capacity, trigger global reset of open centers
	router.ResetAllOpenCenters()

	// [Post-Reset Retry Scan] Second pass: dispatch immediately after capacity restoration
	for attempts := 0; attempts < router.totalCenters; attempts++ {
		targetIndex := (router.currentPointer + attempts) % router.totalCenters
		candidateCenter := router.centers[targetIndex]

		if candidateCenter.CanAccept() {
			candidateCenter.AcceptPackage()
			router.currentPointer = (targetIndex + 1) % router.totalCenters
			return true
		}
	}

	return false
}

// CloseCenterByID [Center Closure] handles permanent shutdown of the designated center node.
func (router *CycleRouter) CloseCenterByID(targetIndex int) {
	if targetIndex >= 0 && targetIndex < router.totalCenters {
		router.centers[targetIndex].CloseCenter()
	}
}

// ProcessEvent [Event Log Dispatch] parses and executes an event log command.
func (router *CycleRouter) ProcessEvent(eventLog string) bool {
	trimmedLog := strings.TrimSpace(eventLog)
	if trimmedLog == "PACKAGE" {
		return router.RoutePackage()
	}

	if strings.HasPrefix(trimmedLog, "CLOSURE ") {
		indexString := strings.TrimPrefix(trimmedLog, "CLOSURE ")
		closedIndex, parseError := strconv.Atoi(strings.TrimSpace(indexString))
		if parseError == nil {
			router.CloseCenterByID(closedIndex)
			return true
		}
	}

	return false
}

// BusiestCenterIndex [Max-Throughput Tie-Breaking] returns the index of the center with maximum volume, breaking ties by largest index.
func (router *CycleRouter) BusiestCenterIndex() int {
	if router.totalCenters == 0 {
		return -1
	}

	highestProcessedCount := -1
	busiestIndex := router.totalCenters - 1

	for centerIndex := 0; centerIndex < router.totalCenters; centerIndex++ {
		currentCount := router.centers[centerIndex].ProcessedCount
		// >= ensures largest index wins in case of ties
		if currentCount >= highestProcessedCount {
			highestProcessedCount = currentCount
			busiestIndex = centerIndex
		}
	}

	return busiestIndex
}
