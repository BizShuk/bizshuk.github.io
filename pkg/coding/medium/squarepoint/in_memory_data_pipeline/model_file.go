package main

import (
	"encoding/csv"
	"io"
	"strings"
)

// ModelFile is a parsed trade CSV: its column header, its valid rows, and
// those rows merged per symbol.
type ModelFile struct {
	Header  []string // column names; nil when the CSV has no header
	Rows    []Row
	Symbols map[string]SymbolNotional // merged rows, keyed by symbol
}

// NewModelFile is the file-level parser: it builds a ModelFile by passing every
// record of rawCSV to ParseRow.
func NewModelFile(rawCSV string) ModelFile {
	file := ModelFile{Symbols: make(map[string]SymbolNotional)}
	r := csv.NewReader(strings.NewReader(rawCSV))
	// Allow variable field counts per line so malformed rows can be skipped
	// without aborting the entire file.
	r.FieldsPerRecord = -1
	// Ignore leading whitespace before quoted fields (e.g. `, " spy ",`).
	r.TrimLeadingSpace = true

	for {
		rec, err := r.Read()
		if err == io.EOF {
			return file
		}
		if err != nil {
			// Skip unparseable CSV lines (e.g., stray unclosed quotes).
			continue
		}
		file.ParseRow(rec)
	}
}

// isHeaderRecord reports whether a record matches the CSV header schema.
func (f *ModelFile) isHeaderRecord(rec []string) bool {
	if len(rec) != 5 {
		return false
	}
	return strings.EqualFold(strings.TrimSpace(rec[0]), "timestamp") &&
		strings.EqualFold(strings.TrimSpace(rec[1]), "symbol") &&
		strings.EqualFold(strings.TrimSpace(rec[2]), "price") &&
		strings.EqualFold(strings.TrimSpace(rec[3]), "qty") &&
		strings.EqualFold(strings.TrimSpace(rec[4]), "side")
}

// ParseRow is the row-level parser: it converts one CSV record into a Row,
// appends it to Rows, merges it into Symbols, and reports whether it was added. A header record is
// stored in Header; blank and malformed records are skipped.
func (f *ModelFile) ParseRow(rec []string) bool {
	if f.isHeaderRecord(rec) {
		f.Header = trimFields(rec)
		return false
	}
	if len(rec) != 5 || isBlankRecord(rec) {
		return false
	}

	symbol := strings.ToUpper(strings.TrimSpace(rec[1]))
	if symbol == "" {
		return false
	}
	price, ok := parsePositive(rec[2])
	if !ok {
		return false
	}
	qty, ok := parsePositive(rec[3])
	if !ok {
		return false
	}

	row := Row{
		Timestamp: strings.TrimSpace(rec[0]),
		Symbol:    symbol,
		Price:     price,
		Qty:       qty,
		Side:      strings.ToUpper(strings.TrimSpace(rec[4])),
	}
	f.Rows = append(f.Rows, row)

	merged := f.Symbols[symbol]
	merged.Symbol = symbol
	merged.Total += row.Notional()
	f.Symbols[symbol] = merged
	return true
}
