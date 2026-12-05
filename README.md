# South Dakota Report Card Explorer v3

A single, build-free, GitHub Pages-ready vanilla-JavaScript package.

## Included

- Unified Schools, Measures, Cohort Builder, and Downloads workspace
- Real normalized data in `data/state.json` and `data/schools.json`
- Query chips and shareable URL state
- Browser-local named saved views
- Configurable school-year and field-level CSV export
- School profile pages
- Cohort KPI cards
- School-level and support-status donut charts
- Cohort measure dot plot
- ELA distribution histogram
- Enhanced school table
- Responsive and accessible presentation

## Upload through the GitHub website

Upload the contents of this folder to the repository root. Do not upload the containing folder as a nested directory.

The repository root should contain:

```text
index.html
app.js
styles.css
404.html
robots.txt
README.md
DATA-SOURCES.md
VALIDATION.md
data/
```

Use GitHub Pages with:

```text
Deploy from a branch
main
/(root)
```

## Local review

```bash
python3 -m http.server 8080
```

Open `http://localhost:8080/#explorer`.
