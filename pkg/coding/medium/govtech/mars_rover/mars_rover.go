package main

import "fmt"

// CollisionPolicy defines how a rover reacts when 'M' is blocked by a boundary or another rover.
type CollisionPolicy int

const (
	// IgnoreBlockedMove skips the blocked 'M' instruction and continues remaining commands.
	IgnoreBlockedMove CollisionPolicy = iota
	// AbortRoverOnBlock stops executing further commands for the blocked rover.
	AbortRoverOnBlock
)

// RoverSpec describes a rover's initial placement and command sequence.
type RoverSpec struct {
	StartX   int
	StartY   int
	Heading  byte
	Commands string
}

// SimulateRovers [Fleet Orchestration] deploys all rovers onto the plateau and executes their commands sequentially.
func SimulateRovers(maxX int, maxY int, specs []RoverSpec, policy CollisionPolicy) ([]RoverState, error) {
	// [Grid Bounds & Occupancy]
	plateau, err := NewPlateau(maxX, maxY)
	if err != nil {
		return nil, err
	}

	// [Initial Rover Placement]
	rovers := make([]*Rover, len(specs))
	for i := 0; i < len(specs); i++ {
		rover, roverErr := NewRover(specs[i].StartX, specs[i].StartY, specs[i].Heading)
		if roverErr != nil {
			return nil, roverErr
		}
		if placeErr := plateau.Place(rover.pos); placeErr != nil {
			return nil, placeErr
		}
		rovers[i] = rover
	}

	// [Sequential Command Execution]
	for i := 0; i < len(specs); i++ {
		rover := rovers[i]
		commands := specs[i].Commands
		for cmdIdx := 0; cmdIdx < len(commands); cmdIdx++ {
			switch commands[cmdIdx] {
			case 'L':
				rover.TurnLeft()
			case 'R':
				rover.TurnRight()
			case 'M':
				// [Heading & Step Calculation]
				nextPos := rover.NextPosition()
				// [Grid Bounds & Occupancy]
				if plateau.TryMove(rover.pos, nextPos) {
					rover.MoveTo(nextPos)
				} else if policy == AbortRoverOnBlock {
					// [Collision Policy Handling]
					goto nextRover
				}
			default:
				return nil, fmt.Errorf("invalid command %q at index %d", commands[cmdIdx], cmdIdx)
			}
		}
	nextRover:
	}

	results := make([]RoverState, len(rovers))
	for i := 0; i < len(rovers); i++ {
		results[i] = rovers[i].State()
	}
	return results, nil
}
