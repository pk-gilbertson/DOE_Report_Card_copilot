# Data definitions

| Field | Definition |
|---|---|
| `id` | Stable public school identifier used by application routes. |
| `name` | Published school name. |
| `district` | Published district name. |
| `grades` | School grade span or grade-band label. |
| `years` | Object keyed by academic year. |
| `ela`, `math`, `science` | Published assessment proficiency values when available. |
| `attendance` | Published attendance measure. |
| `graduation` | Published graduation measure for applicable schools. |
| `perPupil` | Published per-pupil spending value. |
| `teacherExperience` | Published average educator experience measure. |

Null values mean unavailable, not applicable, or suppressed. No ranking or composite score is created.
