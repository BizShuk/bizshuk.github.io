package main

// Modulus [Modulus Key Normalization] maps a running prefix sum to the key that makes equal keys mean
// "the difference is a multiple of divisor".
type Modulus struct {
	divisor int
}

// NewModulus [Modulus Key Normalization] normalises divisor: a negative divisor behaves like |divisor|.
func NewModulus(divisor int) *Modulus {
	if divisor < 0 {
		divisor = -divisor
	}
	return &Modulus{divisor: divisor}
}

// Key [Modulus Key Normalization] returns sum mod divisor in [0, divisor). For divisor == 0 only an exact difference of 0
// counts, so the raw sum is the key.
func (modulus *Modulus) Key(sum int) int {
	if modulus.divisor == 0 {
		return sum
	}
	remainder := sum % modulus.divisor
	if remainder < 0 {
		remainder += modulus.divisor
	}
	return remainder
}
