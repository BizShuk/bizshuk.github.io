package main

// TimeResolver [Time Pattern Resolution] fills every '?' in an "HH:MM" pattern to produce the latest valid time.
type TimeResolver interface {
	Resolve(clockPattern string) string
}

const hiddenDigit = '?'
