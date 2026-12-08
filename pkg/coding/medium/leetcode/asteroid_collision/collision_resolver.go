package main

// CollisionOutcome describes what happens when a left-side asteroid meets a right-side asteroid.
type CollisionOutcome int

const (
	// LeftSurvives means the left-side asteroid destroys the right-side asteroid.
	LeftSurvives CollisionOutcome = iota
	// RightSurvives means the right-side asteroid destroys the left-side asteroid.
	RightSurvives
	// BothDestroyed means both asteroids destroy each other.
	BothDestroyed
	// NoCollision means the two asteroids do not collide.
	NoCollision
)

// CollisionResolver [Pairwise Collision Resolution] computes the outcome of a collision between two adjacent particles.
type CollisionResolver struct{}

// NewCollisionResolver creates a new CollisionResolver instance.
func NewCollisionResolver() *CollisionResolver {
	return &CollisionResolver{}
}

// WillCollide [Pairwise Collision Resolution] determines whether a left-side particle and a right-side particle will collide.
// A collision occurs if:
// 1. leftAsteroid > 0 (moving right) and rightAsteroid < 0 (moving left)
// 2. leftAsteroid > 0 (moving right) and rightAsteroid == 0 (stationary)
// 3. leftAsteroid == 0 (stationary) and rightAsteroid < 0 (moving left)
func (resolver *CollisionResolver) WillCollide(leftAsteroid, rightAsteroid int) bool {
	if leftAsteroid > 0 && rightAsteroid < 0 {
		return true
	}
	if leftAsteroid > 0 && rightAsteroid == 0 {
		return true
	}
	if leftAsteroid == 0 && rightAsteroid < 0 {
		return true
	}
	return false
}

// Resolve [Pairwise Collision Resolution] calculates the collision outcome when leftAsteroid and rightAsteroid meet.
func (resolver *CollisionResolver) Resolve(leftAsteroid, rightAsteroid int) CollisionOutcome {
	if !resolver.WillCollide(leftAsteroid, rightAsteroid) {
		return NoCollision
	}

	// [Mass Comparison]
	leftMass := leftAsteroid
	if leftMass < 0 {
		leftMass = -leftMass
	}

	rightMass := rightAsteroid
	if rightMass < 0 {
		rightMass = -rightMass
	}

	if leftMass > rightMass {
		return LeftSurvives
	}
	if rightMass > leftMass {
		return RightSurvives
	}
	return BothDestroyed
}
