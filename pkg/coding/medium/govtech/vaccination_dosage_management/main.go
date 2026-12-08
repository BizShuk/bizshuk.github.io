package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates RecordValidator and DefaultRegimenPolicy on dirty data.
func Example_integration() {
	validator := NewRecordValidator()
	birth, _ := validator.ParseDate("1990-05-01")
	ref, _ := validator.ParseDate("2026-11-24")

	raw := []DoseRecord{
		{Brand: "Pfizer", Date: "2021-06-15"},
		{Brand: "Pfizer", Date: "2021-06-01"},
		{Brand: "Pfizer", Date: "2021-06-01"},
		{Brand: "Pfizer", Date: "2021-06-25"},
	}
	sanitized := validator.Sanitize(raw, birth, ref)
	fmt.Printf("Sanitized unique valid dates: %d\n", len(sanitized))

	policy := NewDefaultRegimenPolicy()
	status := policy.Evaluate(sanitized, birth, ref)
	fmt.Printf("Fully vaccinated: %v (valid doses: %d)\n", status.IsFullyVaccinated, status.ValidPrimaryDoses)
	// Output:
	// Sanitized unique valid dates: 3
	// Fully vaccinated: true (valid doses: 2)
}
