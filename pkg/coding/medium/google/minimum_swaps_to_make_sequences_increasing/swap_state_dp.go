package main

import "math"

// SwapStateDP [Rolling Swap State DP] keeps the rolling keep/swap minimum swap counts of a prefix.
type SwapStateDP struct {
	keepCost int // minimum swaps when the current position is not swapped
	swapCost int // minimum swaps when the current position is swapped
}

// NewSwapStateDP starts at position 0: keeping costs 0, swapping costs 1.
func NewSwapStateDP() *SwapStateDP {
	return &SwapStateDP{keepCost: 0, swapCost: 1}
}

// Advance [Rolling Swap State DP] moves the state machine one position forward using the given transition.
func (d *SwapStateDP) Advance(transition PairTransition) {
	nextKeep, nextSwap := math.MaxInt, math.MaxInt
	// [Same-State Transition]
	if transition.InOrder() {
		nextKeep = min(nextKeep, d.keepCost)
		nextSwap = min(nextSwap, d.swapCost+1)
	}
	// [Cross-State Transition]
	if transition.CrossOrder() {
		nextKeep = min(nextKeep, d.swapCost)
		nextSwap = min(nextSwap, d.keepCost+1)
	}
	d.keepCost, d.swapCost = nextKeep, nextSwap
}

// Keep [Rolling Swap State DP] returns the current keep-state cost.
func (d *SwapStateDP) Keep() int { return d.keepCost }

// Swap [Rolling Swap State DP] returns the current swap-state cost.
func (d *SwapStateDP) Swap() int { return d.swapCost }

// Best [Rolling Swap State DP] returns the minimum of both states.
func (d *SwapStateDP) Best() int { return min(d.keepCost, d.swapCost) }
