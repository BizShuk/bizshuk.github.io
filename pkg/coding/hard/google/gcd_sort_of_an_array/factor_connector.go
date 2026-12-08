package main

import ds "coding/pkg/data_structure/union_find"

// FactorConnector [Factor Union-Find] unions every value with its prime factors so values sharing a prime become connected.
type FactorConnector struct {
	sieve     *SmallestPrimeFactorSieve
	unionFind *ds.UnionFind
}

// NewFactorConnector allocates one union-find node per integer in [0, maxValue].
func NewFactorConnector(sieve *SmallestPrimeFactorSieve, maxValue int) *FactorConnector {
	return &FactorConnector{sieve: sieve, unionFind: ds.NewUnionFind(maxValue + 1)}
}

// Connect [Factor Union-Find] links value with each of its distinct prime factors.
func (f *FactorConnector) Connect(value int) {
	for _, prime := range f.sieve.DistinctPrimes(value) {
		f.unionFind.Union(value, prime)
	}
}

// SameComponent [Factor Union-Find] reports whether two values can reach each other through legal swaps.
func (f *FactorConnector) SameComponent(valueA, valueB int) bool {
	return f.unionFind.Connected(valueA, valueB)
}
