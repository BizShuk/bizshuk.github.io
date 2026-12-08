package main

// ProcessingCenter [Center Capacity State] encapsulates runtime metrics and capacity states for a single node.
type ProcessingCenter struct {
	CenterID          int
	MaxCapacity       int
	RemainingCapacity int
	IsClosed          bool
	ProcessedCount    int
}

// NewProcessingCenter initializes an operational processing center with full capacity.
func NewProcessingCenter(centerID int, maxCapacity int) *ProcessingCenter {
	return &ProcessingCenter{
		CenterID:          centerID,
		MaxCapacity:       maxCapacity,
		RemainingCapacity: maxCapacity,
		IsClosed:          false,
		ProcessedCount:    0,
	}
}

// CanAccept [Center Capacity State] evaluates whether this center is eligible to receive a package.
func (center *ProcessingCenter) CanAccept() bool {
	return !center.IsClosed && center.RemainingCapacity > 0
}

// AcceptPackage [Center Capacity State] decrements available capacity and records a successfully processed transaction.
func (center *ProcessingCenter) AcceptPackage() {
	if center.CanAccept() {
		center.RemainingCapacity--
		center.ProcessedCount++
	}
}

// ResetCapacity [Cluster Capacity Reset] restores available capacity to maximum if the node remains operational.
func (center *ProcessingCenter) ResetCapacity() {
	if !center.IsClosed {
		center.RemainingCapacity = center.MaxCapacity
	}
}

// CloseCenter [Center Closure] permanently deactivates this center.
func (center *ProcessingCenter) CloseCenter() {
	center.IsClosed = true
	center.RemainingCapacity = 0
}
