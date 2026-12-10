---
platform: general
level: medium
company: govtech
time_complexity: easy O(R log R) -> hard O(R log R)
space_complexity: easy O(R) -> hard O(R)
---

# Vaccination Dosage Management

- Business analogy: In a national health verification portal, citizen vaccination records arrive from clinics with dirty, out-of-order, duplicated, or invalid entries. The eligibility engine must sanitize records defensively and determine whether a citizen meets the "Fully Vaccinated" standard.

## Problem

Given a `CitizenProfile` (birth date, age exemption rules, and raw `DoseRecord` list) and a `referenceDate`, determine whether the citizen is **Fully Vaccinated**.

- **Conditions**:
  - **Null / Empty Guard**: `nil` profile, empty `BirthDate`, or invalid `referenceDate` returns `false` with a descriptive error.
  - **Date Validation**: Invalid `YYYY-MM-DD` strings, future dates (`doseDate > referenceDate`), and dates before `BirthDate` are rejected/skipped.
  - **Deduplication & Ordering**: Raw records may be unsorted and contain duplicate entries on the same calendar day; sort chronologically and keep at most one primary dose per day.
  - **Interval & Brand Rules**:
    - Single-dose brands (e.g. `"Janssen"`) require `1` valid primary dose.
    - Two-dose brands (`"Pfizer"`, `"Moderna"`, `"Sinovac"`) or mixed regimens require `2` valid primary doses separated by at least `minIntervalDays` (default `21` days).
    - Records flagged as `IsBooster` do not count toward the primary series unless primary is complete.
  - **Age Exemption**: Citizens under `exemptUnderAge` (e.g. `< 5` years old on `referenceDate`) are marked exempt (`FullyVaccinated = true`).
- **Flow**:
  1. Parse `referenceDate` and `profile.BirthDate`, verifying `birthDate <= referenceDate`.
  2. Check age exemption on `referenceDate`.
  3. Sanitize, validate, sort, and deduplicate `profile.Records` via `RecordValidator`.
  4. Walk valid primary doses in chronological order, enforcing `minIntervalDays` between accepted doses, and evaluate against `RegimenPolicy`.
- **What It Looks For**: A `VaccinationStatus` (`IsFullyVaccinated`, `ValidPrimaryDoses`, `Reason`) and an `error` only for malformed system/profile inputs.

### Signature

```go
func EvaluateVaccination(profile *CitizenProfile, referenceDate string) (VaccinationStatus, error)
```

### Constraints

- $0 \le \text{len}(\text{Records}) \le 10^4$
- Dates formatted as `YYYY-MM-DD` (UTC).

### Worked Example

`BirthDate = "1990-05-01"`, `referenceDate = "2026-11-24"`, raw records:
1. `{"Pfizer", "2021-06-15", false}`
2. `{"Pfizer", "2021-06-01", false}` (unsorted)
3. `{"Pfizer", "2021-06-01", false}` (same-day duplicate -> ignored)
4. `{"Pfizer", "2021-06-25", false}` (only 10 days after `2021-06-15` -> interval `< 21` days -> invalid)

```mermaid
flowchart LR
    Raw["4 Raw Records"] --> Clean["Sort & Dedupe: 06-01, 06-15, 06-25"]
    Clean --> D1["06-01: Dose 1 accepted"]
    D1 --> D2["06-15: 14 days < 21 -> skipped"]
    D2 --> D3["06-25: 24 days >= 21 -> Dose 2 accepted -> Fully Vaccinated"]
```

## 解題口訣

> **口訣:** 先洗資料再套規則: 過濾未來或出生前無效日期並按日去重排序, 再依序檢查劑數, 最小間隔天數, 排除加強針與年齡豁免.

## Sub-problems

1. Defensive record parsing, date bounds, deduplication, and chronological sorting -> `record_validator.go` (`RecordValidator`), $O(R \log R)$ time, $O(R)$ space.
2. Brand regimen, minimum interval, booster exclusion, and age exemption -> `regimen_policy.go` (`RegimenPolicy`), $O(R)$ time, $O(1)$ space.
3. Entry point orchestrating validation and evaluation -> `vaccination_dosage_management.go` (`EvaluateVaccination`), $O(R \log R)$ time.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `[]parsedDose` | Validated `time.Time` + normalized brand | Enables chronological `sort.Slice` and exact day-delta arithmetic | $O(R \log R)$ time, $O(R)$ space |
| `map[string]int` (`brandRequiredDoses`) | Canonical brand -> required primary doses | Separates clinical rules from validation logic | $O(1)$ lookup |

## Solving Direction

- Dirty inputs (nil pointers, future dates, same-day duplicates, unsorted arrays, insufficient intervals) cause naive counters (`len(records) >= 2`) to fail silently.
- Separating `RecordValidator` (data hygiene) from `RegimenPolicy` (clinical rules) keeps each invariant testable and easy to extend when new brands or age rules are introduced.

## Composition

```mermaid
flowchart LR
    Client["Client / Interviewer"] --> Entry["EvaluateVaccination"]
    Entry --> Validator["RecordValidator.Sanitize"]
    Validator --> Policy["RegimenPolicy.Evaluate"]
    Policy --> Result["VaccinationStatus"]
```

## Edge Cases

- `profile == nil` -> returns error.
- Empty `Records` -> `IsFullyVaccinated = false` (unless age-exempt).
- Future dose date or dose date before `BirthDate` -> skipped as invalid.
- Same-day duplicate records -> counted once.
- Insufficient interval between doses (e.g. 10 days < 21 days) -> second dose ignored; later valid dose still counts.
- Single-dose brand (`Janssen`) -> 1 valid primary dose suffices.
- Booster-only record without primary series -> does not satisfy primary requirement.
