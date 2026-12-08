package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration factorizes values, connects them through prime nodes, and checks sortability.
func Example_integration() {
	nums := []int{10, 5, 9, 3, 15}

	sieve := NewSmallestPrimeFactorSieve(15)
	for _, value := range nums {
		fmt.Printf("primes(%d) = %v\n", value, sieve.DistinctPrimes(value))
	}

	connector := NewFactorConnector(sieve, 15)
	for _, value := range nums {
		connector.Connect(value)
	}
	fmt.Printf("10 ~ 3: %v\n", connector.SameComponent(10, 3))

	fmt.Printf("Checker: %v\n", NewSortabilityChecker(connector).CanSort(nums))

	// Output:
	// primes(10) = [2 5]
	// primes(5) = [5]
	// primes(9) = [3]
	// primes(3) = [3]
	// primes(15) = [3 5]
	// 10 ~ 3: true
	// Checker: true
}
