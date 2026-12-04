# Data visualization verification

The prototype was executed against a verification fixture containing values extracted from the supplied official public download workbooks.

## Statewide values checked

| Measure | 2024–2025 | 2025–2026 |
|---|---:|---:|
| ELA proficiency | 51.62% | 49.72% |
| Mathematics proficiency | 44.25% | 44.51% |
| Science proficiency | 44.41% | 42.92% |
| Attendance rate | 79.52% | 80.06% |
| On-time graduation | 86.07% | 87.75% |

## School values checked

C.C. Lee Elementary - 05:

| Measure | 2024–2025 | 2025–2026 |
|---|---:|---:|
| ELA proficiency | 65.96% | 59.24% |
| Mathematics proficiency | 73.94% | 76.09% |

## Checks performed

- JavaScript syntax check passed.
- JSON parsing passed.
- React page loaded in headless Chromium.
- Horizontal bar widths use the source values and scale against the largest value in the rendered series.
- Donut totals use the filtered cohort count.
- Tables render the same values as the visual encodings.
- Null values render as “Unavailable,” not zero.
- CSV download preserves blanks for unavailable data.

## Production data instruction

The `data/` folder in this package is a small verification fixture. For the full deployed explorer, retain or restore the repository's complete normalized `data/state.json` and `data/schools.json` files before publishing.
