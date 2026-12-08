package main

import "fmt"

var (
	clockwiseHeadings = [4]byte{'N', 'E', 'S', 'W'}
	headingDeltas     = [4]Position{
		{X: 0, Y: 1},  // N
		{X: 1, Y: 0},  // E
		{X: 0, Y: -1}, // S
		{X: -1, Y: 0}, // W
	}
)

// RoverState captures a rover's observable coordinates and heading.
type RoverState struct {
	X       int
	Y       int
	Heading byte
}

// Rover [Heading & Step Calculation] encapsulates position and modular heading rotation.
type Rover struct {
	pos    Position
	dirIdx int
}

// NewRover [Heading & Step Calculation] constructs a Rover at (startX, startY) facing heading ('N', 'E', 'S', 'W').
func NewRover(startX int, startY int, heading byte) (*Rover, error) {
	dirIdx := -1
	for i := 0; i < len(clockwiseHeadings); i++ {
		if clockwiseHeadings[i] == heading {
			dirIdx = i
			break
		}
	}
	if dirIdx == -1 {
		return nil, fmt.Errorf("invalid heading %q: must be N, E, S, or W", heading)
	}
	return &Rover{
		pos:    Position{X: startX, Y: startY},
		dirIdx: dirIdx,
	}, nil
}

// TurnLeft [Heading & Step Calculation] rotates the rover 90 degrees counter-clockwise.
func (r *Rover) TurnLeft() {
	r.dirIdx = (r.dirIdx + 3) % 4
}

// TurnRight [Heading & Step Calculation] rotates the rover 90 degrees clockwise.
func (r *Rover) TurnRight() {
	r.dirIdx = (r.dirIdx + 1) % 4
}

// NextPosition [Heading & Step Calculation] computes the target coordinate one step ahead without mutating state.
func (r *Rover) NextPosition() Position {
	delta := headingDeltas[r.dirIdx]
	return Position{
		X: r.pos.X + delta.X,
		Y: r.pos.Y + delta.Y,
	}
}

// MoveTo [Heading & Step Calculation] commits a validated step to nextPos.
func (r *Rover) MoveTo(nextPos Position) {
	r.pos = nextPos
}

// State [Heading & Step Calculation] returns the rover's current RoverState.
func (r *Rover) State() RoverState {
	return RoverState{
		X:       r.pos.X,
		Y:       r.pos.Y,
		Heading: clockwiseHeadings[r.dirIdx],
	}
}
