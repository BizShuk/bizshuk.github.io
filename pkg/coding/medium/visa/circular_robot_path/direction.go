package main

// Direction [Cardinal Direction Vector] represents the 4 cardinal compass orientations.
type Direction int

const (
	DirectionNorth Direction = 0
	DirectionEast  Direction = 1
	DirectionSouth Direction = 2
	DirectionWest  Direction = 3
)

// TurnLeft [Cardinal Direction Vector] rotates orientation 90 degrees counter-clockwise.
func (dir Direction) TurnLeft() Direction {
	return (dir + 3) % 4
}

// TurnRight [Cardinal Direction Vector] rotates orientation 90 degrees clockwise.
func (dir Direction) TurnRight() Direction {
	return (dir + 1) % 4
}

// StepDelta [Cardinal Direction Vector] returns the coordinate displacement (deltaX, deltaY) for 1 forward unit.
func (dir Direction) StepDelta() (int, int) {
	switch dir {
	case DirectionNorth:
		return 0, 1
	case DirectionEast:
		return 1, 0
	case DirectionSouth:
		return 0, -1
	case DirectionWest:
		return -1, 0
	default:
		return 0, 0
	}
}
