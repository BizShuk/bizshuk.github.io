package main

// HourFiller [Coupled Hour Filling] fills the two hour digits, which constrain each other.
type HourFiller struct{}

// NewHourFiller creates an HourFiller.
func NewHourFiller() *HourFiller {
	return &HourFiller{}
}

// Fill [Coupled Hour Filling] replaces hidden hour digits in clockDigits[0] and clockDigits[1] with their largest legal values.
func (f *HourFiller) Fill(clockDigits *[5]byte) {
	// [Hour Tens Selection]
	if clockDigits[0] == hiddenDigit {
		if clockDigits[1] != hiddenDigit && clockDigits[1] >= '4' {
			clockDigits[0] = '1'
		} else {
			clockDigits[0] = '2'
		}
	}
	// [Hour Ones Selection]
	if clockDigits[1] == hiddenDigit {
		if clockDigits[0] == '2' {
			clockDigits[1] = '3'
		} else {
			clockDigits[1] = '9'
		}
	}
}
