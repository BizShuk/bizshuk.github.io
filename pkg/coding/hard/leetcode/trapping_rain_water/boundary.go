package main

// Boundary [Boundary Water Level] is the water level on one side: the tallest bar seen so far.
type Boundary struct {
	level int
}

// NewBoundary returns a boundary with no bar seen yet.
func NewBoundary() *Boundary {
	return &Boundary{}
}

// Level [Boundary Water Level] reports the current water level.
func (boundary *Boundary) Level() int {
	return boundary.level
}

// Absorb [Boundary Water Level] raises the level to height if taller and returns the water held above that bar.
func (boundary *Boundary) Absorb(height int) int {
	if height > boundary.level {
		boundary.level = height
	}
	return boundary.level - height
}
