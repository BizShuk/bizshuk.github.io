package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates how CollisionResolver and AsteroidSimulator
// operate step-by-step.
func Example_integration() {
	resolver := NewCollisionResolver()
	fmt.Println("WillCollide(5, -5):", resolver.WillCollide(5, -5))
	fmt.Println("WillCollide(5, 0):", resolver.WillCollide(5, 0))
	fmt.Println("WillCollide(0, -5):", resolver.WillCollide(0, -5))
	fmt.Println("WillCollide(-5, 5):", resolver.WillCollide(-5, 5))

	simulator := NewAsteroidSimulator()
	sampleAsteroids := []int{10, 2, 0, -5}
	for _, asteroid := range sampleAsteroids {
		simulator.Process(asteroid)
	}
	fmt.Println("Simulator survivors:", simulator.Survivors())
	// Output:
	// WillCollide(5, -5): true
	// WillCollide(5, 0): true
	// WillCollide(0, -5): true
	// WillCollide(-5, 5): false
	// Simulator survivors: [10]
}
