# Data sources

The normalized JSON was generated from the supplied South Dakota School Report Card workbooks for student performance, student progress, school environment, high-school completion, college and career readiness, educator qualifications, per-pupil spending, and school results.

- Statewide summaries use the `All Districts / All Schools / All Students` row.
- School records join on district identifier plus school identifier.
- Asterisks, blanks, and unavailable source cells are stored as null.
- Latest 2024–2025 and 2025–2026 statewide values were extracted from the supplied files earlier in this project.
- The design does not infer geographic boundaries, city, county, ZIP code, or grades because a directory/geographic source was not provided.
