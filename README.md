# South Dakota Report Card Explorer, vanilla JS

This drop-in static site replaces the earlier School Explorer with a unified **Report Card Explorer**.

## Included
- query-string-backed facets and search
- shareable query URL
- named saved views in browser local storage
- cohort summary and coverage workflow
- configurable school-year CSV export
- Schools, Measures, Cohort builder, and Downloads tabs

## Run locally
Serve the repository root over HTTP, for example:

```bash
python3 -m http.server 8080
```

Open `http://localhost:8080/#explorer`.

Do not open `index.html` directly from the file system because browser security rules may block JSON fetches.
