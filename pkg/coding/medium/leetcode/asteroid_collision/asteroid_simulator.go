package main

// AsteroidSimulator [Stack Survivor Tracking] tracks surviving asteroids using a LIFO stack.
type AsteroidSimulator struct {
	survivorStack []int
	resolver      *CollisionResolver
}

// NewAsteroidSimulator constructs an empty AsteroidSimulator.
func NewAsteroidSimulator() *AsteroidSimulator {
	return &AsteroidSimulator{
		survivorStack: make([]int, 0),
		resolver:      NewCollisionResolver(),
	}
}

// Process [Stack Survivor Tracking] feeds the next incoming asteroid into the simulation, resolving any collisions.
func (simulator *AsteroidSimulator) Process(incomingAsteroid int) {
	currentAsteroid := incomingAsteroid
	isCurrentDestroyed := false

	for len(simulator.survivorStack) > 0 {
		topAsteroid := simulator.survivorStack[len(simulator.survivorStack)-1]

		// [Pairwise Collision Resolution]
		if !simulator.resolver.WillCollide(topAsteroid, currentAsteroid) {
			break
		}

		outcome := simulator.resolver.Resolve(topAsteroid, currentAsteroid)
		switch outcome {
		case LeftSurvives:
			// Top asteroid on stack destroys incoming asteroid
			isCurrentDestroyed = true
		case RightSurvives:
			// Incoming asteroid destroys top asteroid on stack
			simulator.survivorStack = simulator.survivorStack[:len(simulator.survivorStack)-1]
		case BothDestroyed:
			// Both asteroids destroy each other
			simulator.survivorStack = simulator.survivorStack[:len(simulator.survivorStack)-1]
			isCurrentDestroyed = true
		}

		if isCurrentDestroyed {
			break
		}
	}

	// [Survivor Stack Push]
	if !isCurrentDestroyed {
		simulator.survivorStack = append(simulator.survivorStack, currentAsteroid)
	}
}

// Simulate [Stack Survivor Tracking] runs the complete collision simulation over the provided asteroid sequence.
func (simulator *AsteroidSimulator) Simulate(asteroids []int) []int {
	for _, asteroid := range asteroids {
		simulator.Process(asteroid)
	}
	return simulator.Survivors()
}

// Survivors [Stack Survivor Tracking] returns a copy of the surviving asteroids currently in the simulator.
func (simulator *AsteroidSimulator) Survivors() []int {
	result := make([]int, len(simulator.survivorStack))
	copy(result, simulator.survivorStack)
	return result
}
