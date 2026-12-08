package main

import (
	"errors"
	"fmt"
	"sort"
	"strings"
	"time"
)

const dateLayout = "2006-01-02"

// DoseRecord represents a raw vaccination entry from an external registry.
type DoseRecord struct {
	Brand     string
	Date      string
	IsBooster bool
}

// CitizenProfile represents a citizen's demographic and vaccination history.
type CitizenProfile struct {
	BirthDate string
	Records   []DoseRecord
}

type parsedDose struct {
	brand     string
	date      time.Time
	isBooster bool
}

// RecordValidator [Record Sanitization] sanitizes, validates, deduplicates, and sorts raw vaccination records.
type RecordValidator struct{}

// NewRecordValidator constructs a RecordValidator.
func NewRecordValidator() *RecordValidator {
	return &RecordValidator{}
}

// ParseDate [Date Parsing] parses a YYYY-MM-DD date string in UTC.
func (v *RecordValidator) ParseDate(rawDate string) (time.Time, error) {
	trimmed := strings.TrimSpace(rawDate)
	if trimmed == "" {
		return time.Time{}, errors.New("empty date string")
	}
	parsed, err := time.Parse(dateLayout, trimmed)
	if err != nil {
		return time.Time{}, fmt.Errorf("invalid date %q: %w", rawDate, err)
	}
	return parsed.UTC(), nil
}

// Sanitize [Record Sanitization] filters invalid/future/pre-birth records, deduplicates same-day entries, and sorts chronologically.
func (v *RecordValidator) Sanitize(records []DoseRecord, birthDate time.Time, refDate time.Time) []parsedDose {
	if len(records) == 0 {
		return nil
	}

	// [Date & Bounds Filtering]
	valid := make([]parsedDose, 0, len(records))
	for i := 0; i < len(records); i++ {
		rec := records[i]
		brand := strings.ToLower(strings.TrimSpace(rec.Brand))
		if brand == "" {
			continue
		}
		doseDate, err := v.ParseDate(rec.Date)
		if err != nil {
			continue
		}
		if doseDate.Before(birthDate) || doseDate.After(refDate) {
			continue
		}
		valid = append(valid, parsedDose{
			brand:     brand,
			date:      doseDate,
			isBooster: rec.IsBooster,
		})
	}

	// [Chronological Sorting]
	sort.Slice(valid, func(leftIdx, rightIdx int) bool {
		if !valid[leftIdx].date.Equal(valid[rightIdx].date) {
			return valid[leftIdx].date.Before(valid[rightIdx].date)
		}
		// Prefer primary dose over booster if both are logged on the same day.
		return !valid[leftIdx].isBooster && valid[rightIdx].isBooster
	})

	// [Same-Day Deduplication]
	deduped := make([]parsedDose, 0, len(valid))
	seenDate := make(map[string]bool)
	for i := 0; i < len(valid); i++ {
		dayKey := valid[i].date.Format(dateLayout)
		if seenDate[dayKey] {
			continue
		}
		seenDate[dayKey] = true
		deduped = append(deduped, valid[i])
	}
	return deduped
}
