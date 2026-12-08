package main

import "time"

// VaccinationStatus summarizes the evaluation outcome for a citizen.
type VaccinationStatus struct {
	IsFullyVaccinated bool
	ValidPrimaryDoses int
	Reason            string
}

// RegimenPolicy [Regimen Eligibility Evaluation] encodes clinical rules for brand doses, intervals, and age exemptions.
type RegimenPolicy struct {
	minIntervalDays int
	exemptUnderAge  int
	singleDoseBrand map[string]bool
}

// NewDefaultRegimenPolicy constructs the standard vaccination policy.
func NewDefaultRegimenPolicy() *RegimenPolicy {
	return &RegimenPolicy{
		minIntervalDays: 21,
		exemptUnderAge:  5,
		singleDoseBrand: map[string]bool{
			"janssen": true,
			"johnson": true,
		},
	}
}

// CompletedYears [Age Exemption Check] calculates full age in years on refDate.
func (p *RegimenPolicy) CompletedYears(birthDate time.Time, refDate time.Time) int {
	years := refDate.Year() - birthDate.Year()
	if refDate.Month() < birthDate.Month() ||
		(refDate.Month() == birthDate.Month() && refDate.Day() < birthDate.Day()) {
		years--
	}
	return years
}

// Evaluate [Regimen Eligibility Evaluation] determines whether sanitized doses satisfy the primary vaccination regimen.
func (p *RegimenPolicy) Evaluate(doses []parsedDose, birthDate time.Time, refDate time.Time) VaccinationStatus {
	// [Age Exemption Check]
	if p.CompletedYears(birthDate, refDate) < p.exemptUnderAge {
		return VaccinationStatus{
			IsFullyVaccinated: true,
			ValidPrimaryDoses: 0,
			Reason:            "age_exempt",
		}
	}

	acceptedCount := 0
	requiredDoses := 2
	var lastAcceptedDate time.Time

	// [Interval & Brand Regimen Walk]
	for i := 0; i < len(doses); i++ {
		dose := doses[i]
		if dose.isBooster {
			continue
		}
		if acceptedCount == 0 {
			acceptedCount = 1
			lastAcceptedDate = dose.date
			if p.singleDoseBrand[dose.brand] {
				requiredDoses = 1
			}
			continue
		}

		daysSinceLast := int(dose.date.Sub(lastAcceptedDate).Hours() / 24)
		if daysSinceLast < p.minIntervalDays {
			continue
		}
		acceptedCount++
		lastAcceptedDate = dose.date
	}

	// [Eligibility Determination]
	if acceptedCount >= requiredDoses {
		return VaccinationStatus{
			IsFullyVaccinated: true,
			ValidPrimaryDoses: acceptedCount,
			Reason:            "primary_series_complete",
		}
	}

	return VaccinationStatus{
		IsFullyVaccinated: false,
		ValidPrimaryDoses: acceptedCount,
		Reason:            "insufficient_valid_primary_doses",
	}
}
