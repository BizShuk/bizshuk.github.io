package main

// RobotSimulator [Cycle Trajectory Simulation] maintains coordinate position and heading direction.
type RobotSimulator struct {
	positionX        int
	positionY        int
	currentDirection Direction
}

// NewRobotSimulator creates a simulator positioned at origin facing North.
func NewRobotSimulator() *RobotSimulator {
	return &RobotSimulator{
		positionX:        0,
		positionY:        0,
		currentDirection: DirectionNorth,
	}
}

// ExecuteInstruction [Cycle Trajectory Simulation] executes a single command byte ('G', 'L', 'R').
func (simulator *RobotSimulator) ExecuteInstruction(command byte) {
	// [Cardinal Direction Vector]
	switch command {
	case 'G':
		deltaX, deltaY := simulator.currentDirection.StepDelta()
		simulator.positionX += deltaX
		simulator.positionY += deltaY
	case 'L':
		simulator.currentDirection = simulator.currentDirection.TurnLeft()
	case 'R':
		simulator.currentDirection = simulator.currentDirection.TurnRight()
	}
}

// SimulateCycle [Cycle Trajectory Simulation] processes a full sequence of movement instructions once.
func (simulator *RobotSimulator) SimulateCycle(instructions string) {
	for instructionIndex := 0; instructionIndex < len(instructions); instructionIndex++ {
		simulator.ExecuteInstruction(instructions[instructionIndex])
	}
}

// IsBounded [Bounded Cycle Criterion] evaluates whether the robot's infinite path remains within a bounded circle.
func (simulator *RobotSimulator) IsBounded() bool {
	atOrigin := simulator.positionX == 0 && simulator.positionY == 0
	facingNorth := simulator.currentDirection == DirectionNorth
	return atOrigin || !facingNorth
}
