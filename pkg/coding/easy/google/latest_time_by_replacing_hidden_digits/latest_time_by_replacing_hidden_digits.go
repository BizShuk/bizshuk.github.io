package main

// GreedyTimeResolver [Greedy Time Resolution] fills hour digits then minute digits, highest position first.
type GreedyTimeResolver struct {
	hourFiller   *HourFiller
	minuteFiller *MinuteFiller
}

// NewGreedyTimeResolver creates a GreedyTimeResolver.
func NewGreedyTimeResolver() *GreedyTimeResolver {
	return &GreedyTimeResolver{hourFiller: NewHourFiller(), minuteFiller: NewMinuteFiller()}
}

// Resolve [Greedy Time Resolution] returns the latest valid time for clockPattern.
func (r *GreedyTimeResolver) Resolve(clockPattern string) string {
	var clockDigits [5]byte
	copy(clockDigits[:], clockPattern)
	// [Coupled Hour Filling]
	r.hourFiller.Fill(&clockDigits)
	// [Independent Minute Filling]
	r.minuteFiller.Fill(&clockDigits)
	return string(clockDigits[:])
}
