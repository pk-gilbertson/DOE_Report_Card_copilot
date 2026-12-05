# Integrated v3 verification

Verified against the packaged normalized cohort data in `data/schools.json`.

## Full cohort

- School records: 871
- Districts: 151
- Latest-record average ELA: 50.9%
- Latest-record average mathematics: 43.9%
- Latest-record average attendance: 83.5%
- School-level donut total: 871
- Support-status donut total: 871
- Dot-plot measures: 5
- ELA histogram bands: 5
- Visible school-table limit: 100 rows; CSV export retains the complete cohort

## Filter test

Selecting `Aberdeen 06-1` produced:

- 11 schools
- 1 district
- 50.4% average ELA
- 48.0% average mathematics
- 85.4% average attendance
- URL state: `#explorer?district=Aberdeen+06-1&tab=schools`

## Runtime checks

- `node --check app.js`: passed
- Browser load in Chromium: passed
- Browser console/page errors: none
- Two donut charts rendered
- Five dot-plot rows rendered
- Five histogram bars rendered
- Query filter recalculated all KPI and visual values
- URL state updated after filtering
