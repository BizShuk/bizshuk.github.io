package main

// MinuteFiller [Independent Minute Filling] fills the two minute digits, which are independent of each other.
type MinuteFiller struct{}

// NewMinuteFiller creates a MinuteFiller.
func NewMinuteFiller() *MinuteFiller {
	return &MinuteFiller{}
}

// Fill [Independent Minute Filling] replaces hidden minute digits in clockDigits[3] and clockDigits[4] with their largest legal values.
func (f *MinuteFiller) Fill(clockDigits *[5]byte) {
	// [Minute Tens Selection]
	if clockDigits[3] == hiddenDigit {
		clockDigits[3] = '5'
	}
	// [Minute Ones Selection]
	if clockDigits[4] == hiddenDigit {
		clockDigits[4] = '9'
	}
}
