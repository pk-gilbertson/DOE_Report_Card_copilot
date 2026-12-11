# Data dictionary
- `entityId`: stable normalized entity identifier.
- `year`: academic reporting year.
- `measureId`: key in `measures.json`.
- `value`: official published display value represented in the pilot.
- `numerator`: published numerator when available.
- `denominator`: published denominator or related population count when available.
- `sourceId`: key in `sources.json`.
- `status`: publication status. The pilot uses `official` only.

An asterisk in source data is treated as suppressed by the ingestion rules and must never become zero.
