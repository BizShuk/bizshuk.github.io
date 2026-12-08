package main

import "fmt"

// Position represents a 2D integer coordinate on the plateau.
type Position struct {
	X int
	Y int
}

// Plateau [Grid Bounds & Occupancy] manages grid boundaries and occupied rover positions.
type Plateau struct {
	maxX     int
	maxY     int
	occupied map[Position]bool
}

// NewPlateau creates a Plateau with bounds [0..maxX, 0..maxY].
func NewPlateau(maxX int, maxY int) (*Plateau, error) {
	if maxX < 0 || maxY < 0 {
		return nil, fmt.Errorf("plateau dimensions must be non-negative: (%d, %d)", maxX, maxY)
	}
	return &Plateau{
		maxX:     maxX,
		maxY:     maxY,
		occupied: make(map[Position]bool),
	}, nil
}

// IsWithinBounds [Grid Bounds & Occupancy] reports whether pos lies inside [0..maxX, 0..maxY].
func (p *Plateau) IsWithinBounds(pos Position) bool {
	return pos.X >= 0 && pos.X <= p.maxX && pos.Y >= 0 && pos.Y <= p.maxY
}

// IsOccupied [Grid Bounds & Occupancy] reports whether another rover is currently at pos.
func (p *Plateau) IsOccupied(pos Position) bool {
	return p.occupied[pos]
}

// Place [Grid Bounds & Occupancy] registers a rover's initial position, rejecting out-of-bounds or occupied cells.
func (p *Plateau) Place(pos Position) error {
	if !p.IsWithinBounds(pos) {
		return fmt.Errorf("initial position (%d, %d) out of bounds (%d, %d)", pos.X, pos.Y, p.maxX, p.maxY)
	}
	if p.IsOccupied(pos) {
		return fmt.Errorf("initial position (%d, %d) is already occupied", pos.X, pos.Y)
	}
	p.occupied[pos] = true
	return nil
}

// TryMove [Grid Bounds & Occupancy] attempts to relocate a rover from currentPos to nextPos.
// Returns true if the move succeeded, or false if blocked by boundary or collision.
func (p *Plateau) TryMove(currentPos Position, nextPos Position) bool {
	if !p.IsWithinBounds(nextPos) || p.IsOccupied(nextPos) {
		return false
	}
	delete(p.occupied, currentPos)
	p.occupied[nextPos] = true
	return true
}
