package main

// SmallestPrimeFactorSieve [SPF Prime Sieve] stores the smallest prime factor of every value up to a limit.
type SmallestPrimeFactorSieve struct {
	smallestFactor []int
}

// NewSmallestPrimeFactorSieve [SPF Prime Sieve] builds the table for values in [0, maxValue].
func NewSmallestPrimeFactorSieve(maxValue int) *SmallestPrimeFactorSieve {
	smallestFactor := make([]int, maxValue+1)
	for candidate := 2; candidate <= maxValue; candidate++ {
		if smallestFactor[candidate] != 0 {
			continue
		}
		for multiple := candidate; multiple <= maxValue; multiple += candidate {
			if smallestFactor[multiple] == 0 {
				smallestFactor[multiple] = candidate
			}
		}
	}
	return &SmallestPrimeFactorSieve{smallestFactor: smallestFactor}
}

// DistinctPrimes [Prime Factorization] returns the distinct prime factors of value in ascending order; 1 has none.
func (s *SmallestPrimeFactorSieve) DistinctPrimes(value int) []int {
	primes := make([]int, 0, 6)
	for remaining := value; remaining > 1; {
		prime := s.smallestFactor[remaining]
		primes = append(primes, prime)
		for remaining%prime == 0 {
			remaining /= prime
		}
	}
	return primes
}
